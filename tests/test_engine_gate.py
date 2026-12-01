import unittest
from runtime.engine_gate import validate_log
class EngineGate(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(validate_log("completed",0)["status"],"PASS")
    def test_known_warning(self):
        self.assertEqual(validate_log("mkdir: missing operand",0)["status"],"PASS_KNOWN_LAUNCHER_WARNING")
    def test_errors_with_zero_exit(self):
        for text in ("java.lang.NullPointerException", "Runtime error: Java error: nil value detected", "An error has occurred", "OutOfMemoryError"):
            with self.subTest(text=text), self.assertRaises(RuntimeError):validate_log(text,0)
    def test_process_failure(self):
        with self.assertRaises(RuntimeError):validate_log("",1)
