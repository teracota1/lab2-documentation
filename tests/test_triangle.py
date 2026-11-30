import unittest
from src.triangle import area
from src.triangle import perimeter

class RectangleTestCase(unittest.TestCase):

    def test_int_perimetr(self):
        result = perimeter(5, 6, 8)
        self.assertEqual(result, 19)
    
    def test_float_perimetr(self):
        result = perimeter(5.3, 6.2, 8.6)
        self.assertAlmostEqual(result, 20.1)
    
    def test_zero_perimetr(self):
        result = perimeter(0, 5.3, 6.2)
        self.assertAlmostEqual(result, 11.5)
    
    def test_int_area(self):
        result = area(5, 4)
        self.assertAlmostEqual(result, 10)
    
    def test_float_area(self):
        result = area(5.3, 4.2)
        self.assertAlmostEqual(result, 11.13)

    def test_zero_area(self):
        result = area(5, 0)
        self.assertAlmostEqual(result, 0)