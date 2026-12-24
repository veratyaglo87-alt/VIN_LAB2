import unittest
from vin_checker import find_vins, is_valid_vin

class VinCheckerTests(unittest.TestCase):
    def test_valid_vin(self):
        self.assertTrue(is_valid_vin("1HGCM82633A004352"))

    def test_forbidden_letter(self):
        self.assertFalse(is_valid_vin("1HGCM82633A00I352"))

    def test_wrong_length(self):
        self.assertFalse(is_valid_vin("1HGCM82633A00435"))

    def test_find_multiple(self):
        self.assertEqual(find_vins("VIN 1HGCM82633A004352; 1M8GDM9AXKP042788"),
                         ["1HGCM82633A004352", "1M8GDM9AXKP042788"])

if __name__ == "__main__":
    unittest.main()
