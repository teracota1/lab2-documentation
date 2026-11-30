import unittest
import math
from src.circle import area
from src.circle import perimeter

class RectangleTestCase(unittest.TestCase):

    def test_int_perimetr(self):
        result = perimeter(5)
        self.assertAlmostEqual(result, 10 * math.pi)
    
    def test_float_perimetr(self):
        result = perimeter(5.3)
        self.assertAlmostEqual(result, 10.6 * math.pi)

    def test_zero_perimetr(self):
        result = perimeter(0)
        self.assertAlmostEqual(result, 0)
    
    def test_int_area(self):
        result = area(5)
        self.assertAlmostEqual(result, 25 * math.pi)
    
    def test_float_area(self):
        result = area(5.3)
        self.assertAlmostEqual(result, 28.09 * math.pi)

    def test_zero_area(self):
        result = area(0)
        self.assertEqual(result, 0)