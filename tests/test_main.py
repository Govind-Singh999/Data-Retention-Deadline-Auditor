import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import run

class Tests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(run({'as_of': '2026-01-11', 'retention_days': {'demo': 10}, 'records': [{'id': 'r1', 'category': 'demo', 'created': '2026-01-01', 'hold': False}]}), {'counts': {'review-due': 1}, 'records': [{'id': 'r1', 'review_date': '2026-01-11', 'status': 'review-due'}]})
    def test_valid_1(self):
        self.assertEqual(run({'as_of': '2026-01-11', 'retention_days': {'demo': 1}, 'records': [{'id': 'r1', 'category': 'demo', 'created': '2026-01-01', 'hold': True}]}), {'counts': {'hold': 1}, 'records': [{'id': 'r1', 'review_date': '2026-01-02', 'status': 'hold'}]})
    def test_valid_2(self):
        self.assertEqual(run({'as_of': '2026-01-11', 'retention_days': {'demo': 10}, 'records': []}), {'counts': {}, 'records': []})
    def test_invalid_0(self):
        with self.assertRaises(ValueError): run({'as_of': '2026-02-30', 'retention_days': {'a': 1}, 'records': []})
    def test_invalid_1(self):
        with self.assertRaises(ValueError): run({'as_of': '2026-01-01', 'retention_days': {'a': -1}, 'records': []})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): run({'as_of': '2026-01-01', 'retention_days': {'a': 1}, 'records': [{'id': 'r1', 'category': 'a', 'created': '2026-01-02', 'hold': False}]})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): run({})
    def test_cli(self):
        p=subprocess.run([sys.executable,'-B','main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'bad.json'; path.write_text('{bad')
            p=subprocess.run([sys.executable,'-B','main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
