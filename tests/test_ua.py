import unittest

import ua_parser as up


class TestParse(unittest.TestCase):
    def test_chrome_windows(self):
        result = up.parse("Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0 Safari/537.36")
        self.assertEqual(result["browser"], "Chrome")
        self.assertEqual(result["os"], "Windows 10/11")

    def test_edge_android(self):
        result = up.parse("Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120 Mobile EdgA/120")
        self.assertEqual(result["browser"], "Edge")
        self.assertEqual(result["os"], "Android")

    def test_unknown(self):
        self.assertEqual(up.parse("curl/8.0"), {"browser": "unknown", "os": "unknown"})


if __name__ == "__main__":
    unittest.main()
