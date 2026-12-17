import unittest
from converter import convert_length, convert_weight, convert_temperature

class LengthTests(unittest.TestCase):
    def test_km_to_m(self):
        self.assertAlmostEqual(convert_length(1, "km", "m"), 1000.0, places=4)

    def test_cm_to_inch(self):
        self.assertAlmostEqual(convert_length(100, "cm", "inch"), 39.3701, places=4)

    def test_bad_unit_is_refused(self):
        with self.assertRaises(ValueError):
            convert_length(5, "mile", "km")

class WeightTests(unittest.TestCase):
    def test_lb_to_kg(self):
        self.assertAlmostEqual(convert_weight(1, "lb", "kg"), 0.4536, places=4)

class TemperatureTests(unittest.TestCase):
    def test_c_to_f_boiling(self):
        self.assertAlmostEqual(convert_temperature(100, "C", "F"), 212.0, places=4)

    def test_negative_40_c_to_f(self):
        self.assertAlmostEqual(convert_temperature(-40, "C", "F"), -40.0, places=4)

    def test_below_absolute_zero_is_refused(self):
        with self.assertRaises(ValueError):
            convert_temperature(-1, "K", "C")

if __name__ == "__main__":
    unittest.main()