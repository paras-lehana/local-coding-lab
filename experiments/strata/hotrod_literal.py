"""Collect one cold literal from the pinned Qwen4 HotRod serve protocol."""

import ctypes
from hashlib import sha256
from math import isfinite
from pathlib import Path
import subprocess
from time import monotonic
from typing import BinaryIO, Callable, Mapping, Sequence


class ProtocolError(RuntimeError):
    """The child's protocol did not match the frozen native request."""


MAX_LINE = 16 * 1024
EXPECTED_INFO = {
    "context": "2048",
    "kv": "int8",
    "kv_resident": "0",
    "expert_slots": "0",
    "spec": "2",
    "lookup": "0",
    "prefill_cap": "128",
}
EOS_IDS = {248044, 248046}


def _line(output: BinaryIO, transcript: BinaryIO) -> bytes:
    raw = output.readline(MAX_LINE + 1)
    transcript.write(raw)
    transcript.flush()
    if not raw or len(raw) > MAX_LINE or not raw.endswith(b"\n"):
        raise ProtocolError("EOF or incomplete native line")
    return raw.rstrip(b"\r\n")


def _startup(output: BinaryIO, transcript: BinaryIO) -> dict[str, str]:
    fields = _line(output, transcript).split()
    if not fields or fields[0] != b"INFO":
        raise ProtocolError("missing native startup INFO")
    info = {}
    for raw in fields[1:]:
        key, delim, value = raw.decode("ascii").partition("=")
        if delim and key:
            if key in info:
                raise ProtocolError("duplicate field in native startup INFO")
            info[key] = value
    if any(info.get(key) != value for key, value in EXPECTED_INFO.items()):
        raise ProtocolError("unexpected effective native settings")
    if _line(output, transcript) != b"READY 2048 stop":
        raise ProtocolError("different native readiness banner")
    return info


def _count(value: bytes) -> int:
    if not value.isdigit():
        raise ProtocolError("invalid native count")
    return int(value)


def _finish(fields: list[bytes], tokens: list[int]) -> dict:
    if len(fields) < 16:
        raise ProtocolError("incomplete DONE counters")
    if (_count(fields[1]), _count(fields[2]), _count(fields[8]), _count(fields[14])) != (len(tokens), 28, 0, 28):
        raise ProtocolError("DONE counts differ from the cold request")
    if _count(fields[6]) or _count(fields[7]):
        raise ProtocolError("drafting used in the non-drafted control")
    finish = fields[5].decode("ascii")
    has_eos = bool(tokens and tokens[-1] in EOS_IDS)
    if finish not in {"stop", "length"} or (finish == "stop") != has_eos:
        raise ProtocolError("DONE reason differs from the terminal token")
    if finish == "length" and len(tokens) != 16:
        raise ProtocolError("DONE length does not match the output cap")
    metrics = {key: float(fields[index]) for key, index in
               (("prompt_ms", 3), ("decode_ms", 4), ("file_read_mb", 13))}
    if not all(isfinite(value) and value >= 0.0 for value in metrics.values()):
        raise ProtocolError("invalid native timing or byte counter")
    return {"finish": finish, "stop_token": tokens[-1] if has_eos else None,
            "ram_reads": _count(fields[11]), "file_reads": _count(fields[12]), **metrics}


def collect_literal(
    output: BinaryIO,
    input_stream: BinaryIO,
    transcript: BinaryIO,
    wire: bytes,
    wire_sha256: str,
    decode_tokens: Callable[[list[int]], str],
    *,
    before_request: Callable[[Mapping[str, str]], None] | None = None,
) -> dict:
    """Record effective settings and a single request. The owner enforces the wall deadline."""
    if sha256(wire).hexdigest() != wire_sha256:
        raise ProtocolError("frozen request bytes changed")
    startup = monotonic()
    info = _startup(output, transcript)
    ready_seconds = monotonic() - startup
    if before_request is not None:
        before_request(info)
    start = monotonic()
    input_stream.write(wire)
    input_stream.flush()
    stream_tokens = []
    first_visible = None
    resumed = False
    read_complete = False
    progress = []
    while True:
        fields = _line(output, transcript).split()
        event = fields[0] if fields else b""
        if event == b"RESUME" and fields == [b"RESUME", b"0"] and not resumed:
            resumed = True
        elif event == b"PP" and resumed and not read_complete and len(fields) == 5:
            done, total = _count(fields[1]), _count(fields[2])
            if not 0 < done <= total <= 28 or len(progress) >= 64:
                raise ProtocolError("invalid cold prefill progress")
            progress.append([done, total])
        elif event == b"REUSED" and fields == [b"REUSED", b"0"] and resumed and not read_complete:
            read_complete = True
        elif event == b"T" and read_complete and len(fields) == 2:
            token = _count(fields[1])
            if len(stream_tokens) >= 16 or token >= 248320 or (stream_tokens and stream_tokens[-1] in EOS_IDS):
                raise ProtocolError("unexpected token or token after EOS")
            if first_visible is None and token not in EOS_IDS:
                first_visible = monotonic() - start
            stream_tokens.append(token)
        elif event == b"DONE" and read_complete:
            metrics = _finish(fields, stream_tokens)
            break
        elif event == b"ERR":
            raise ProtocolError("native engine reported a request error")
        else:
            raise ProtocolError("unexpected native request frame")
    latency = monotonic() - start
    input_stream.write(b"QUIT\n")
    input_stream.flush()
    visible_tokens = stream_tokens[:-1] if metrics["stop_token"] is not None else stream_tokens
    visible = decode_tokens(visible_tokens)
    return {"settings": info, "token_ids": stream_tokens, "visible_token_ids": visible_tokens,
            "visible": visible, "literal_pass": metrics["finish"] == "stop" and visible == "READY",
            "ready_seconds_after_pipe_open": ready_seconds, "first_content_token_seconds": first_visible,
            "request_seconds": latency,
            "prefill_progress": progress, **metrics}


def run_owned_literal(
    command: Sequence[str],
    cwd: Path,
    output: Path,
    environment: Mapping[str, str],
    wire: bytes,
    wire_sha256: str,
    decode_tokens: Callable[[list[int]], str],
    *,
    before_request: Callable[[Mapping[str, str]], None] | None = None,
) -> dict:
    """Run the selected engine inside the caller's already admitted Windows Job."""
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.GetCurrentProcess.restype = ctypes.c_void_p
    kernel.IsProcessInJob.argtypes = (ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(ctypes.c_int))
    kernel.IsProcessInJob.restype = ctypes.c_int
    inside = ctypes.c_int()
    if not kernel.IsProcessInJob(kernel.GetCurrentProcess(), None, ctypes.byref(inside)) or not inside.value:
        raise ProtocolError("worker lacks inherited Windows Job containment")
    if not command or not Path(command[0]).is_absolute():
        raise ProtocolError("worker requires the pinned absolute executable")
    if sha256(wire).hexdigest() != wire_sha256:
        raise ProtocolError("frozen request bytes changed")
    output.mkdir()
    with (output / "engine.stderr").open("xb") as errors, (output / "engine.stdout").open("xb") as transcript:
        with subprocess.Popen(
            list(command), cwd=cwd, env=dict(environment), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=errors, creationflags=subprocess.CREATE_NO_WINDOW,
        ) as child:
            assert child.stdout is not None and child.stdin is not None
            try:
                result = collect_literal(
                    child.stdout, child.stdin, transcript, wire, wire_sha256, decode_tokens,
                    before_request=before_request,
                )
                child.stdin.close()
                result["exit_code"] = child.wait(timeout=8)
                result["literal_pass"] = result["literal_pass"] and result["exit_code"] == 0
            finally:
                if child.poll() is None:
                    child.kill()
                    child.wait(timeout=8)
    return result
