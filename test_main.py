import unittest

from main import ENTRY, MAX_CHARS, validate


class EntryGateTest(unittest.TestCase):
    def test_entry_within_gate(self):
        self.assertEqual(validate(ENTRY), ENTRY)
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), MAX_CHARS)

    def test_entry_takes_a_side_with_reason(self):
        lowered = ENTRY.lower()
        self.assertIn("2027", ENTRY)
        self.assertTrue("agents" in lowered or "humans" in lowered)
        self.assertIn("everyday apps", lowered)

    def test_rejects_too_long(self):
        with self.assertRaises(ValueError):
            validate("x" * (MAX_CHARS + 1))

    def test_rejects_blank_and_multiline(self):
        with self.assertRaises(ValueError):
            validate("   ")
        with self.assertRaises(ValueError):
            validate("one line\nanother line")


if __name__ == "__main__":
    unittest.main()
