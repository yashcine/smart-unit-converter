"""Tests for Smart Unit Converter, based on VirtualWorks test_cases.csv."""

import unittest

from converter import convert_length, convert_weight, convert_temperature


class TestSmartUnitConverter(unittest.TestCase):
    def test_length_cases_from_virtualworks_csv(self):
        cases = [
            (1, "km", "m", 1000.0),
            (2.5, "m", "cm", 250.0),
            (100, "cm", "inch", 39.3701),
            (12, "inch", "cm", 30.48),
            (5000, "m", "km", 5.0),
            (0, "km", "inch", 0.0),
        ]
        for value, from_unit, to_unit, expected in cases:
            with self.subTest(value=value, from_unit=from_unit, to_unit=to_unit):
                self.assertAlmostEqual(
                    convert_length(value, from_unit, to_unit), expected, places=4
                )

    def test_weight_cases_from_virtualworks_csv(self):
        cases = [
            (1, "kg", "g", 1000.0),
            (1, "lb", "kg", 0.4536),
            (70, "kg", "lb", 154.3236),
            (250, "g", "lb", 0.5512),
            (2.2, "lb", "g", 997.9032),
        ]
        for value, from_unit, to_unit, expected in cases:
            with self.subTest(value=value, from_unit=from_unit, to_unit=to_unit):
                self.assertAlmostEqual(
                    convert_weight(value, from_unit, to_unit), expected, places=4
                )

    def test_temperature_cases_from_virtualworks_csv(self):
        cases = [
            (0, "C", "F", 32.0),
            (100, "C", "F", 212.0),
            (-40, "C", "F", -40.0),
            (98.6, "F", "C", 37.0),
            (0, "K", "C", -273.15),
            (25, "C", "K", 298.15),
            (-459.67, "F", "K", 0.0),
        ]
        for value, from_unit, to_unit, expected in cases:
            with self.subTest(value=value, from_unit=from_unit, to_unit=to_unit):
                self.assertAlmostEqual(
                    convert_temperature(value, from_unit, to_unit), expected, places=4
                )

    def test_temperature_below_absolute_zero_is_rejected(self):
        invalid_cases = [
            (-300, "C", "F"),
            (-1, "K", "C"),
            (-500, "F", "C"),
            (-273.16, "C", "K"),
        ]
        for value, from_unit, to_unit in invalid_cases:
            with self.subTest(value=value, from_unit=from_unit):
                with self.assertRaises(ValueError):
                    convert_temperature(value, from_unit, to_unit)

    def test_unknown_length_unit_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_length(5, "mile", "km")

    def test_unknown_weight_unit_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_weight(5, "stone", "kg")

    def test_unknown_temperature_unit_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_temperature(20, "R", "C")


if __name__ == "__main__":
    unittest.main()
