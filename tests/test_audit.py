import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

import audit


class AuditTests(unittest.TestCase):
    def test_fragment(self):
        self.assertEqual(audit.unique_offset("ABCDEF", "CDE"), 2)
        self.assertEqual(audit.unique_offset("ABCDEF", "ABCDEF"), 0)

    def test_unmappable(self):
        for fragment in ("AB", "", "Q"):
            with self.assertRaises(ValueError):
                audit.unique_offset("ABAB", fragment)

    def test_renumbered(self):
        # Compare identities after dropping arbitrary local numbering.
        for start in (1, 81):
            records = dict(enumerate("BCD", start))
            self.assertEqual(audit.unique_offset("ABCDE", "".join(records.values())), 1)

    def test_missing(self):
        self.assertEqual(audit.coverage(4, [4, 1]), [True, False, False, True])

    def test_bad_positions(self):
        for positions in ([1, 1], [0], [14], [1.0], [True], []):
            with self.assertRaises(ValueError):
                audit.coverage(13, positions)

    def test_coordinates(self):
        left = {"a": (1, 2, 3), "b": (4, 5, 6)}
        right = {"b": (4, 5, 6), "a": (1.0005, 2, 3)}
        self.assertTrue(audit.same_atoms(left, right))
        self.assertFalse(audit.same_atoms(left, right, 0))
        self.assertFalse(audit.same_atoms(left, {"b": (4, 5, 6)}))

    def test_box(self):
        self.assertEqual(audit.split_frame([1,2,3,8,9,10],1,True), ([1,2,3],[8,9,10]))
        self.assertEqual(audit.split_frame([1,2,3],1,False), ([1,2,3],[]))
        self.assertEqual(audit.frame_demo(), [True, False])

    def test_invalid_frames(self):
        for row, box in [([1,2],False), ([1,2,3],True), ([1,2,3],None),
                         ([1,2,3,4,5,6],False), ([1,2,float('nan')],False)]:
            with self.assertRaises(ValueError):
                audit.split_frame(row,1,box)

    def test_clocks(self):
        self.assertEqual(audit.time_check(1,1000), "equal readings")
        self.assertEqual(audit.time_check(1,200), "different readings")
        self.assertEqual(audit.time_check(1,None), "unknown")

    def test_layout(self):
        self.assertEqual(audit.frame_counts(81+2*50+7,1,81), (2,7))
        self.assertEqual(audit.frame_counts(81+123,4,81), (1,0))
        with self.assertRaises(ValueError):
            audit.frame_counts(20,5,81)
        with self.assertRaises(ValueError):
            audit.frame_counts(100,0,81)

    def test_cli_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)/"bad.json"
            source.write_text('{"length":13,"poses":{}}')
            r = subprocess.run([sys.executable, audit.__file__, "--input", str(source)],
                               cwd=tmp, capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("Expected six", r.stderr)
            self.assertFalse((Path(tmp)/"build").exists())

    def test_baseline(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, audit.__file__], cwd=tmp, check=True)
            root = Path(tmp)/"build"
            for name in ("summary.json","coverage.svg"):
                self.assertEqual((root/name).read_bytes(), (audit.ROOT/"results"/name).read_bytes())
            ET.parse(root/"coverage.svg")
            data = json.loads((root/"summary.json").read_text())
            self.assertEqual(data["segments"]["equi"]["tail_bytes"], 140735)
            self.assertEqual(data["segments"]["pro1"]["complete"], 20)
            for key, row in data["poses"].items():
                self.assertEqual(row["missing"], [1,2,13] if key.startswith("M1") else [])


if __name__ == "__main__":
    unittest.main()
