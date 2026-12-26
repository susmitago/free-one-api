import unittest

from free_one_api.common import key


class KeyMaskingTest(unittest.TestCase):

    def test_generated_key_is_not_readable(self):
        raw = key.generate_api_key()
        masked = key.mask_api_key(raw)

        self.assertNotIn(raw, masked)
        self.assertNotIn(raw[8:-4], masked)
        self.assertTrue(masked.startswith(raw[:8]))
        self.assertTrue(masked.endswith(raw[-4:]))

    def test_short_or_missing_key_is_hidden_completely(self):
        for raw in ("", "abc", "sk-1234567890123"):
            self.assertEqual(key.mask_api_key(raw), "*" * len(raw))

    def test_long_key_is_masked_too(self):
        raw = "sk-" + "a" * 40 + "b" * 40
        self.assertEqual(key.mask_api_key(raw), "sk-aaaaa" + "*" * 39 + "bbbb")


if __name__ == "__main__":
    unittest.main()
