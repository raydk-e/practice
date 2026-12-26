import unittest

from city_function import names

class NamesTest(unittest.TestCase):
    def test_name_func(self):
        result = names("bhadrak", "odisha")
        self.assertEqual(result, "Bhadrak, Odisha")
    def test_name_population(self):
            result = names("bhadrak", "odisha", 3000)
            self.assertEqual(result, "Bhadrak, Odisha - population 3000")

if __name__ == "__main__":
    unittest.main()
