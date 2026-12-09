"""Grade an explicitly reviewed group of frozen Python and SQLite answers."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import os
import shutil
import sys

from grade_full12_reviewed import (
    EXPECTED, LANGUAGES, PINS, ROOT, TASKS, classify, digest, frozen_questions,
    read, require, selected_source, trusted_helpers,
)


SUITE = ROOT / 'benchmarks/checks/coding-v1/suite.py'
CHECK = SUITE.with_name('evaluate.py')
ISOLATION = ROOT / 'scripts/run_isolated.py'
LANGUAGE_MAP = dict(zip(TASKS, LANGUAGES))
LIMITS = {'address_space_mib': 768, 'cpu_seconds': 20, 'wall_seconds': 40}


def verify_closure(group):
    receipt = group / 'native/receipt.json'
    job = read(receipt)
    require(job['owned_job_empty'] is True and job['owned_process_exited'] is True
            and job['cleanup_errors'] == [], 'The owned native job did not close cleanly')
    before, after = group / 'events-before.json', group / 'events-after.json'
    read(before)
    read(after)
    require(digest(before) == digest(after), 'Tracked Windows events changed during the run')
    return {'receipt_sha256': digest(receipt), 'event_history_sha256': digest(after)}


def verify_case(group, task, expected_prompt, selected):
    """Prove delivery and isolate the reviewed source without changing its content."""
    require(task in TASKS, 'Unknown frozen case')
    folder = group / task
    request, collection = folder / 'request.json', folder / 'collection.json'
    observed = read(collection)
    submitted = read(request)
    payload = submitted['payload']
    require(payload['messages'] == [{'role': 'user', 'content': expected_prompt}]
            and payload['cache_prompt'] is False and payload['seed'] == 73
            and payload['temperature'] == 0 and payload['max_tokens'] == 3072
            and payload['top_p'] == 0.95 and payload['top_k'] == 20 and payload['min_p'] == 0
            and submitted['deadline'] == observed['budget'] == 1200
            and digest(request) == observed['wire_sha256'], 'Frozen request does not match its receipt')
    wire = {'task': task, 'language': LANGUAGE_MAP[task], 'request_sha256': digest(request),
            'collection_sha256': digest(collection), 'response_sha256': observed['response_sha256'],
            'observed_delivery_status': observed['status'], 'expected_checks': EXPECTED[task]}
    if selected is None:
        return wire | {'status': 'unscored-incomplete-or-unreviewed'}, None

    response = folder / 'response.json'
    require(LANGUAGE_MAP[task] in {'python', 'multifile', 'sql'}, 'Case needs a different isolated evaluator')
    require(observed['status'] == 'complete' and observed['finish'] == 'stop'
            and observed['error'] is None and 0 <= observed['whole_seconds'] <= 1200
            and observed['render_tokens'] == observed['usage']['prompt_tokens']
            and digest(response) == wire['response_sha256'] == selected['response_sha256'],
            'Only a hash-pinned completed answer can be graded')
    raw = read(response)
    choices = raw['choices']
    require(len(choices) == 1 and choices[0]['finish_reason'] == 'stop'
            and not choices[0]['message'].get('tool_calls')
            and not (raw.get('benchmark') or {}).get('error'), 'Unexpected final-answer wire form')
    visible = choices[0]['message']['content']
    selection = selected['selection']
    require(selection in ({'kind': 'whole-answer'}, {'kind': 'fence', 'index': 0}),
            'The frozen Python evaluator grades only the entire raw answer or first fence')
    source = selected_source(visible, selection)
    pin = hashlib.sha256(source.encode()).hexdigest()
    require(source and pin == selected['source_sha256'], 'Reviewed source selection changed')
    return wire | {'status': 'reviewed-ready', 'source_sha256': pin,
                   'selection': selection}, visible


def build_plan(group, review):
    """Bind the reviewed cases to their actual completed or incomplete collector rows."""
    require(review['schema'] == 'frozen-group-python-sql-v1', 'Unexpected review schema')
    require(verify_closure(group) == review['closure'], 'Reviewed native closure changed')
    result = group / 'result.json'
    collected = read(result)
    require(digest(result) == review['group_result_sha256'] and not collected.get('error'),
            'The reviewed collector result changed or has an infrastructure error')
    prompts = {entry['id']: entry['prompt'] for entry in frozen_questions(SUITE)}
    approvals = review['cases']
    require(set(approvals) == set(collected['cases']) - {'greeting'}, 'Review case inventory differs')
    plan = []
    for task, selected in approvals.items():
        require(read(group / task / 'collection.json') == collected['cases'][task],
                'Case receipt differs from the collector result')
        plan.append(verify_case(group, task, prompts[task], selected))
    require(any(source is not None for _, source in plan), 'No complete reviewed answer to grade')
    return plan


def isolated_grade(task, visible, destination):
    """Let the original frozen evaluator extract the reviewed final answer once."""
    from run_isolated import base_command, bounded

    helper = trusted_helpers()
    destination.mkdir()
    selected = destination / 'selected-response.json'
    helper.save(selected, {'choices': [{'message': {'content': visible}}]})
    base = base_command([SUITE, CHECK, selected])
    outer_net = os.readlink('/proc/self/ns/net')
    probe_script = (
        'import os,pathlib; '
        "assert all(not pathlib.Path(p).exists() for p in ['/home','/mnt','/root']); "
        f"assert os.readlink('/proc/self/ns/net') != {outer_net!r}; "
        "assert set(os.environ) <= {'HOME','PATH','LC_CTYPE','PWD'}; "
        "assert sorted(p.name for p in pathlib.Path('/work').iterdir()) == "
        "['evaluate.py','selected-response.json','suite.py']; "
        "assert all(os.statvfs(p).f_flag & os.ST_RDONLY for p in pathlib.Path('/work').iterdir()); "
        "print('namespace-ok')"
    )
    probe = bounded(base + ['/usr/bin/python3', '-B', '-c', probe_script])
    probe_path = destination / 'probe.json'
    helper.save(probe_path, probe)
    metadata = {'probe_sha256': digest(probe_path), 'outcome_sha256': None}
    if (probe['status'] != 'exited' or probe['returncode'] != 0
            or probe['stdout'].strip() != 'namespace-ok'):
        return metadata | {'status': 'unscored-isolation-preflight', 'task_pass': None,
                           'checks_passed': None, 'checks_run': None}
    outcome = bounded(base + ['/usr/bin/python3', '-B', '/work/evaluate.py', task,
                              '/work/selected-response.json'], **LIMITS)
    path = destination / 'outcome.json'
    helper.save(path, outcome | {'limits': LIMITS})
    return metadata | classify(outcome, task) | {'outcome_sha256': digest(path)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--group', type=Path, required=True)
    parser.add_argument('--review', type=Path, required=True)
    parser.add_argument('--review-sha256', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    require(sys.platform == 'linux' and shutil.which('bwrap'), 'Use Linux/WSL bubblewrap')
    require(digest(args.review) == args.review_sha256, 'Reviewed manifest bytes changed')
    require(digest(CHECK) == PINS['python'] and digest(ISOLATION) == PINS['isolation'],
            'Frozen grading tools changed')
    plan = build_plan(args.group, read(args.review))
    args.output.mkdir(exist_ok=False)
    sys.path.insert(0, str(ISOLATION.parent))
    rows = []
    for record, source in plan:
        grades = {'task_pass': None, 'checks_passed': None, 'checks_run': None} if source is None else (
            isolated_grade(record['task'], source, args.output / record['task']))
        rows.append(record | grades)
    trusted_helpers().save(args.output / 'grades.json', {'review_sha256': args.review_sha256,
        'adapter_sha256': digest(Path(__file__)), 'grader_pins': PINS, 'tasks': rows})


if __name__ == '__main__':
    main()
