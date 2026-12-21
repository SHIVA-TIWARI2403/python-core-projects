import unittest
from password_strength_checker import (
    check_password,
    evaluate_password,
    generate_strong_password,
)


class TestPasswordChecker(unittest.TestCase):
    def test_rejects_under_eight_characters(self):
        # Regression check: 7-char password with all classes must still fail minimum length 8
        res = check_password("Ab1!xyz")
        self.assertIn("at least 8 characters", res)

    def test_missing_character_classes(self):
        self.assertIn("uppercase", check_password("abcdef1!"))
        self.assertIn("lowercase", check_password("ABCDEF1!"))
        self.assertIn("digit", check_password("Abcdefgh!"))
        self.assertIn("special character", check_password("Abcdefg1"))

    def test_strong_password_and_entropy(self):
        report = evaluate_password("Secure@2026!Pass")
        self.assertEqual(report["summary"], "✅ Password is strong.")
        self.assertEqual(report["rating"], "Strong")
        self.assertGreaterEqual(report["score"], 90)
        self.assertGreater(report["entropy_bits"], 80.0)
        self.assertEqual(report["tips"], [])

    def test_generate_strong_password(self):
        pwd = generate_strong_password(18)
        self.assertEqual(len(pwd), 18)
        self.assertEqual(check_password(pwd), "✅ Password is strong.")

    def test_generate_rejects_short_length(self):
        with self.assertRaises(ValueError):
            generate_strong_password(6)


if __name__ == "__main__":
    unittest.main()
