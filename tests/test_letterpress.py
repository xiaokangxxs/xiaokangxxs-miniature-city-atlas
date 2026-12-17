"""Run from the repository root with python -m unittest discover -s tests -v."""
import os
import unittest

from scripts.letterpress import coordinate, geometry, layer, line


class Labels(unittest.TestCase):
    def test_typical_points(self):
        cases = (("38.748477", True, "38.75°N"), ("114.982968", False, "114.98°E"),
                 ("38.85906", True, "38.86°N"), ("115.49104", False, "115.49°E"),
                 ("39.91659", True, "39.92°N"), ("116.39078", False, "116.39°E"),
                 ("-33.8688", True, "33.87°S"), ("-43.1729", False, "43.17°W"),
                 ("-0", True, "0.00°"), ("-0.005", False, "0.01°W"))
        for value, lat, expected in cases:
            with self.subTest(value=value, lat=lat):
                self.assertEqual(coordinate(value, lat), expected)

    def test_rejects_bad_points(self):
        for value, lat in (("91", True), ("181", False), ("NaN", True), ("Infinity", False),
                           ("0.001", True), ("51°N", True)):
            with self.subTest(value=value, lat=lat), self.assertRaises(ValueError):
                coordinate(value, lat)

    def test_geometry(self):
        self.assertEqual(geometry("1536x2048"), (1536, 2048))
        for value in ("1536x2049", "2048x1536", "100x100", "7500x10000"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                geometry(value)

    def test_single_line_nfc(self):
        self.assertEqual(line(" San Jose\u0301 "), "San José")
        for value in ("", "a\nb", "\u200b"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                line(value)


@unittest.skipUnless(os.environ.get("ATLAS_TEST_FONT"), "Set ATLAS_TEST_FONT to a local Chinese font.")
class Render(unittest.TestCase):
    def setUp(self):
        font = os.environ["ATLAS_TEST_FONT"]
        self.fields = dict(size="768x1024", title="保定", name="Baoding",
                           lat="38.85906", lon="115.49104", note="走，逛西大街去",
                           title_font=font, latin_font=font, note_font=font)

    def test_three_separate_regions(self):
        img, labels = layer(**self.fields)
        self.assertEqual(img.mode, "RGBA")
        self.assertEqual(img.size, (768, 1024))
        self.assertEqual(labels, ("保定", "Baoding   38.86°N  115.49°E", "走，逛西大街去"))
        alpha = img.getchannel("A")
        self.assertIsNotNone(alpha.crop((0, 0, 768, 160)).getbbox())
        self.assertIsNotNone(alpha.crop((0, 160, 768, 210)).getbbox())
        self.assertIsNone(alpha.crop((0, 230, 768, 860)).getbbox())
        self.assertIsNotNone(alpha.crop((300, 860, 768, 1024)).getbbox())
        self.assertIsNone(alpha.crop((0, 860, 200, 1024)).getbbox())

    def test_missing_glyph_stops_export(self):
        with self.assertRaises(ValueError):
            layer(**dict(self.fields, title="保定𓁹"))

    def test_title_never_truncated(self):
        with self.assertRaises(ValueError):
            layer(**dict(self.fields, title="唐" * 45))


if __name__ == "__main__":
    unittest.main()
