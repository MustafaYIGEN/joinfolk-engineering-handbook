"""Tests for merge_ledger.py. Run: python -I -X utf8 test_merge_ledger.py

test_restored_check_* fail against the EDGE-1b / AUTH-1 form of the script, where the theirs-restored assert sat inside a comment
(LEDGER-COMMIT-3, F-AUTH1-1)."""
import json, os, sys, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merge_ledger as ml


def js(o): return (json.dumps(o, indent=2, ensure_ascii=False) + '\n').encode('utf-8')


BASE = {'updated_at': '2026-11-30T10:00:00.000Z', 'node': 'P +a', 'items': [{'id': 1}], 'meta': {'x': 1}}
MINE = {'updated_at': '2026-11-30T12:00:00.000Z', 'updated_at_before_mine': '2026-11-30T10:00:00.000Z', 'node': 'P +a +mine',
        'node_before_mine': 'P +a', 'items': [{'id': 1}, {'id': 'mine'}], 'meta': {'x': 1, 'mine': True}}
THEIRS = {'updated_at': '2026-11-30T11:00:00.000Z', 'node': 'P +a +theirs', 'items': [{'id': 1}, {'id': 'theirs'}],
          'meta': {'x': 1, 'theirs': 'Kahve Durağı'}}


class MergeJson(unittest.TestCase):
    def test_merge_keeps_theirs_and_adds_mine(self):
        out, n, nf = ml.merge_json(js(BASE), js(MINE), js(THEIRS), 'CHECKLIST.json')
        M = json.loads(out)
        self.assertEqual(M['node'], 'P +a +theirs +mine')
        self.assertEqual(M['node_before_mine'], 'P +a +theirs')
        self.assertEqual(M['updated_at'], '2026-11-30T12:00:00.000Z')
        self.assertEqual(M['updated_at_before_mine'], '2026-11-30T11:00:00.000Z')
        self.assertEqual(M['items'], [{'id': 1}, {'id': 'theirs'}, {'id': 'mine'}])
        self.assertEqual(M['meta'], {'x': 1, 'theirs': 'Kahve Durağı', 'mine': True})
        self.assertEqual(nf, 2)

    def test_restored_check_fires_when_undo_does_not_restore_theirs(self):
        # a merge whose undo loses one step must be refused; the commented-out check printed True here
        real = ml.run_undo
        with mock.patch.object(ml, 'run_undo', side_effect=lambda u: real(u[1:])):
            with self.assertRaises(ml.TheirsNotRestored):
                ml.merge_json(js(BASE), js(MINE), js(THEIRS), 'CHECKLIST.json')

    def test_restored_check_fires_when_merge_touches_theirs_without_undo(self):
        real = ml.merge

        def clobbering(w, h, b, path, fixes):
            undo = real(w, h, b, path, fixes)
            if path == 'CHECKLIST.json' and 'theirs' in w.get('meta', {}):
                w['meta']['theirs'] = 'clobbered'  # an unrecorded change to another session's hunk
            return undo
        with mock.patch.object(ml, 'merge', side_effect=clobbering):
            with self.assertRaises(ml.TheirsNotRestored):
                ml.merge_json(js(BASE), js(MINE), js(THEIRS), 'CHECKLIST.json')

    def test_restored_check_compares_bytes(self):
        with self.assertRaises(ml.TheirsNotRestored):
            ml.check_theirs_restored({'a': 1}, {'a': 1}, b'{"a": 1}\n', 'x.json')  # equal objects, different bytes

    def test_theirs_changing_a_leaf_mine_changes_is_refused(self):
        theirs = dict(BASE, meta={'x': 2})
        mine = dict(BASE, meta={'x': 3})
        with self.assertRaises(AssertionError):
            ml.merge_json(js(BASE), js(mine), js(theirs), 'CHECKLIST.json')


class MergeText(unittest.TestCase):
    def test_appended_text(self):
        out, n, ins = ml.merge_appended_text(b'a\nb\n', b'a\nb\nmine\n', b'a\nt\nb\n', 'HANDOFF.md')
        self.assertEqual(out, b'a\nt\nb\nmine\n'); self.assertEqual((n, ins), (5, 1))

    def test_theirs_replacing_a_base_line_is_refused(self):
        with self.assertRaises(AssertionError):
            ml.merge_appended_text(b'a\nb\n', b'a\nb\nmine\n', b'a\nX\n', 'HANDOFF.md')


if __name__ == '__main__':
    unittest.main(verbosity=2)
