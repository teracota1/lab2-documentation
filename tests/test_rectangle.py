import unittest
from src.rectangle import area
from src.rectangle import perimeter

class RectangleTestCase(unittest.TestCase):

    def test_int_perimetr(self):
        result = perimeter(5, 4)
        self.assertEqual(result, 18)
    
    def test_float_perimetr(self):
        result = perimeter(5.3, 4.1)
        self.assertAlmostEqual(result, 18.8)

    def test_zero_perimetr(self):
        result = perimeter(5, 0)
        self.assertAlmostEqual(result, 10)
     
    def test_int_area(self):
        result = area(5, 4)
        self.assertEqual(result, 20)
    
    def test_float_area(self):
        result = area(5.3, 4.1)
        self.assertAlmostEqual(result, 21.73)

    def test_zero_area(self):
        result = area(5, 0)
        self.assertEqual(result, 0)