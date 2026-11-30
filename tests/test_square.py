import unittest
from src.square import area
from src.square import perimeter

class RectangleTestCase(unittest.TestCase):

    def test_int_perimetr(self):
        result = perimeter(5)
        self.assertEqual(result, 20)
    
    def test_float_perimetr(self):
        result = perimeter(5.3)
        self.assertAlmostEqual(result, 21.2)
    
    def test_zero_perimetr(self):
        result = perimeter(0)
        self.assertAlmostEqual(result, 0)
    
    def test_int_area(self):
        result = area(5)
        self.assertEqual(result, 25)
    
    def test_float_area(self):
        result = area(5.3)
        self.assertAlmostEqual(result, 28.09)

    def test_zero_area(self):
        result = area(0)
        self.assertEqual(result, 0)