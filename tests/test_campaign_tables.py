"""Bounded table exports retain every row, column and unmeasured status."""
from copy import deepcopy
import csv
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import campaign
from test_campaign_storage import sample_ledger


class PagedTableTests(unittest.TestCase):
    """Check portable multi-file output without any live model access."""

    def setUp(self) -> None:
        """Use a fresh destination and rows large enough to need paging."""
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.target = Path(self.directory.name) / 'tables'
        self.data = sample_ledger()
        self.data['candidates'][1]['name'] = '=1+2 | "quoted"\nहिन्दी'
        for candidate in self.data['candidates']:
            for row in candidate['configurations']:
                row['notes'] = 'Preserved Unicode हिन्दी / detail ' * 20
        headers, rows = campaign.table_rows(self.data)
        self.limit = max(1024, max(
            len(campaign.render_table(headers, [row], fmt).encode('utf-8'))
            for row in rows for fmt in ('csv', 'markdown')) + 16)

    def test_pages_reconstruct_full_csv_without_losing_columns_or_rows(self):
        """Splitting cannot silently drop settings or not-tried cells."""
        before = deepcopy(self.data)
        campaign.write_paged_tables(self.target, self.data, self.limit)
        manifest = json.loads((self.target / 'manifest.json').read_text())
        self.assertGreater(len(manifest['pages']), 1)
        self.assertEqual(manifest['data_sha256'], campaign.ledger_digest(before))
        all_rows = []
        for page in manifest['pages']:
            for ref in page['files']:
                raw = (self.target / ref['path']).read_bytes()
                self.assertLessEqual(len(raw), self.limit)
                self.assertEqual(len(raw), ref['bytes'])
                self.assertEqual(hashlib.sha256(raw).hexdigest(), ref['sha256'])
                if ref['path'].endswith('.csv'):
                    rows = list(csv.reader(io.StringIO(raw.decode('utf-8'))))
                    self.assertEqual(rows[0], manifest['headers'])
                    self.assertEqual([r[1] for r in rows[1:]],
                                     page['configuration_ids'])
                    all_rows.extend(rows[1:])
        expected = list(csv.reader(io.StringIO(campaign.render(before, 'csv'))))
        self.assertEqual(all_rows, expected[1:])
        self.assertEqual(manifest['rows'], len(all_rows))
        self.assertEqual(self.data, before)

    def test_oversized_row_fails_before_creating_directory(self):
        """A row cannot be truncated to satisfy the public file limit."""
        with self.assertRaisesRegex(campaign.LedgerError, 'row/header'):
            campaign.write_paged_tables(self.target, self.data, 1024)
        self.assertFalse(self.target.exists())

    def test_existing_destination_is_not_reused(self):
        """Preserve an earlier export even when its folder is empty."""
        self.target.mkdir()
        with self.assertRaisesRegex(campaign.LedgerError, 'reuse'):
            campaign.write_paged_tables(self.target, self.data, self.limit)

    def test_manifest_not_published_if_a_page_write_fails(self):
        """An interrupted write cannot advertise a complete export."""
        original = Path.open

        def fail_second_page(path, *args, **kwargs):
            """Simulate a disk failure only in this disposable fixture."""
            if path.name == 'page-0002.csv':
                raise OSError('simulated disk failure')
            return original(path, *args, **kwargs)

        with mock.patch.object(Path, 'open', fail_second_page):
            with self.assertRaisesRegex(OSError, 'simulated'):
                campaign.write_paged_tables(self.target, self.data, self.limit)
        self.assertFalse((self.target / 'manifest.json').exists())

    def test_invalid_page_budget_rejected_without_side_effects(self):
        """Reject bool and bounds above the public-content file ceiling."""
        for limit in (True, 0, 1023, 1024**2):
            with self.subTest(limit=limit):
                with self.assertRaises(campaign.LedgerError):
                    campaign.write_paged_tables(self.target, self.data, limit)
        self.assertFalse(self.target.exists())


if __name__ == '__main__':
    unittest.main()
