import json
import sys
import tempfile
import unittest
from pathlib import Path
from runtime.engine_gate import validate_log, run_engine

class EngineGate(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(validate_log("completed",0)["status"],"PASS")
    def test_known_warning(self):
        self.assertEqual(validate_log("mkdir: missing operand",0)["status"],"PASS_KNOWN_LAUNCHER_WARNING")
    def test_errors_with_zero_exit(self):
        for text in ("java.lang.NullPointerException", "ConcurrentModificationException", "Runtime error: Java error: nil value detected", "An error has occurred", "OutOfMemoryError"):
            with self.subTest(text=text), self.assertRaises(RuntimeError): validate_log(text,0)
    def test_process_failure(self):
        with self.assertRaises(RuntimeError): validate_log("",1)
    def test_failure_receipt(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(RuntimeError):
                run_engine([sys.executable,"-c","print('ConcurrentModificationException')"],d,10)
            self.assertEqual(json.loads((Path(d)/"engine-verification.json").read_text())["status"],"FAIL")
            self.assertIn("ConcurrentModificationException",(Path(d)/"engine.log").read_text())
    def test_raw_console_failure(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"raw"; p.mkdir()
            (p/"console-outputs0.txt").write_text("ConcurrentModificationException")
            with self.assertRaises(RuntimeError):
                run_engine([sys.executable,"-c","print('done')"],d,10)
    def test_timeout_receipt(self):
        with tempfile.TemporaryDirectory() as d:
            import subprocess
            with self.assertRaises(subprocess.TimeoutExpired):
                run_engine([sys.executable,"-c","import time; time.sleep(2)"],d,0.1)
            self.assertEqual(json.loads((Path(d)/"engine-verification.json").read_text())["reason"],"TimeoutExpired")
