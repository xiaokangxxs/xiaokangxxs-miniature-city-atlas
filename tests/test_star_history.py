import unittest
from xml.etree.ElementTree import fromstring

from scripts.star_history import draw


class Stars(unittest.TestCase):
    def test_zero_is_an_observation_not_a_trend(self):
        svg = fromstring(draw({"2026-10-03": 0}))
        self.assertEqual(svg.find(".//{*}polyline").get("points"), "782.00,177.00")
        self.assertIn("FIRST SNAPSHOT", "".join(svg.itertext()))

    def test_elapsed_days_and_unstars(self):
        svg = fromstring(draw({"2026-10-05": 2, "2026-10-02": 4, "2026-10-01": 0}))
        self.assertEqual(svg.find(".//{*}polyline").get("points"),
                         "448.00,177.00 615.00,68.00 1116.00,122.50")

    def test_reject_invalid_observations(self):
        for data in ({}, {"2026-10-01": -1}, {"2026-13-01": 2}, {"2026-10-01": True}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                draw(data)
