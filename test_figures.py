import unittest
import circle
import rectangle
import square
import triangle

class CircleTestCase(unittest.TestCase):
    def test_area_int(self):
        res = circle.area(5)
        self.assertEqual(res, 78.53981633974483)

    def test_area_one(self):
        res = circle.area(1)
        self.assertEqual(res, 3.141592653589793)

    def test_area_two(self):
        res = circle.area(2)
        self.assertEqual(res, 12.566370614359172)

    def test_area_ten(self):
        res = circle.area(10)
        self.assertEqual(res, 314.1592653589793)

    def test_area_float(self):
        res = circle.area(2.5)
        self.assertEqual(res, 19.634954084936208)

    def test_area_half(self):
        res = circle.area(0.5)
        self.assertEqual(res, 0.7853981633974483)

    def test_area_small(self):
        res = circle.area(0.001)
        self.assertEqual(res, 3.1415926535897933e-06)

    def test_area_big(self):
        res = circle.area(1000)
        self.assertEqual(res, 3141592.653589793)

    def test_area_zero(self):
        res = circle.area(0)
        self.assertEqual(res, 0)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_negative_float(self):
        with self.assertRaises(ValueError):
            circle.area(-2.5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            circle.area("5")

    def test_area_none(self):
        with self.assertRaises(TypeError):
            circle.area(None)

    def test_area_list(self):
        with self.assertRaises(TypeError):
            circle.area([5])

    def test_area_negative_big(self):
        with self.assertRaises(ValueError):
            circle.area(-1000)

    def test_perimeter_int(self):
        res = circle.perimeter(5)
        self.assertEqual(res, 31.41592653589793)

    def test_perimeter_one(self):
        res = circle.perimeter(1)
        self.assertEqual(res, 6.283185307179586)

    def test_perimeter_two(self):
        res = circle.perimeter(2)
        self.assertEqual(res, 12.566370614359172)

    def test_perimeter_ten(self):
        res = circle.perimeter(10)
        self.assertEqual(res, 62.83185307179586)

    def test_perimeter_float(self):
        res = circle.perimeter(2.5)
        self.assertEqual(res, 15.707963267948966)

    def test_perimeter_half(self):
        res = circle.perimeter(0.5)
        self.assertEqual(res, 3.141592653589793)

    def test_perimeter_small(self):
        res = circle.perimeter(0.001)
        self.assertEqual(res, 0.006283185307179587)

    def test_perimeter_big(self):
        res = circle.perimeter(1000000)
        self.assertEqual(res, 6283185.307179586)

    def test_perimeter_zero(self):
        res = circle.perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)

    def test_perimeter_negative_float(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-2.5)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            circle.perimeter("5")

    def test_perimeter_none(self):
        with self.assertRaises(TypeError):
            circle.perimeter(None)

    def test_perimeter_list(self):
        with self.assertRaises(TypeError):
            circle.perimeter([5])

    def test_perimeter_negative_big(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-1000)


class SquareTestCase(unittest.TestCase):
    def test_area_int(self):
        res = square.area(5)
        self.assertEqual(res, 25)

    def test_area_one(self):
        res = square.area(1)
        self.assertEqual(res, 1)

    def test_area_two(self):
        res = square.area(2)
        self.assertEqual(res, 4)

    def test_area_ten(self):
        res = square.area(10)
        self.assertEqual(res, 100)

    def test_area_float(self):
        res = square.area(2.5)
        self.assertEqual(res, 6.25)

    def test_area_half(self):
        res = square.area(0.5)
        self.assertEqual(res, 0.25)

    def test_area_small(self):
        res = square.area(0.001)
        self.assertEqual(res, 0.000001)

    def test_area_big(self):
        res = square.area(1000000)
        self.assertEqual(res, 1000000000000)

    def test_area_zero(self):
        res = square.area(0)
        self.assertEqual(res, 0)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-5)

    def test_area_negative_float(self):
        with self.assertRaises(ValueError):
            square.area(-2.5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            square.area("5")

    def test_area_none(self):
        with self.assertRaises(TypeError):
            square.area(None)

    def test_area_list(self):
        with self.assertRaises(TypeError):
            square.area([5])

    def test_area_negative_big(self):
        with self.assertRaises(ValueError):
            square.area(-1000)

    def test_perimeter_int(self):
        res = square.perimeter(5)
        self.assertEqual(res, 20)

    def test_perimeter_one(self):
        res = square.perimeter(1)
        self.assertEqual(res, 4)

    def test_perimeter_two(self):
        res = square.perimeter(2)
        self.assertEqual(res, 8)

    def test_perimeter_ten(self):
        res = square.perimeter(10)
        self.assertEqual(res, 40)

    def test_perimeter_float(self):
        res = square.perimeter(2.5)
        self.assertEqual(res,10)

    def test_perimeter_half(self):
        res = square.perimeter(0.5)
        self.assertEqual(res, 2)

    def test_perimeter_small(self):
        res = square.perimeter(0.001)
        self.assertEqual(res, 0.004)

    def test_perimeter_big(self):
        res = square.perimeter(1000000)
        self.assertEqual(res, 4000000)

    def test_perimeter_zero(self):
        res = square.perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square.perimeter(-5)

    def test_perimeter_negative_float(self):
        with self.assertRaises(ValueError):
            square.perimeter(-2.5)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            square.perimeter("5")

    def test_perimeter_none(self):
        with self.assertRaises(TypeError):
            square.perimeter(None)

    def test_perimeter_list(self):
        with self.assertRaises(TypeError):
            square.perimeter([5])

    def test_perimeter_negative_big(self):
        with self.assertRaises(ValueError):
            square.perimeter(-1000)


class RectangleTestCase(unittest.TestCase):
    def test_area_int(self):
        res = rectangle.area(5, 2)
        self.assertEqual(res, 10)

    def test_area_one(self):
        res = rectangle.area(1, 1)
        self.assertEqual(res, 1)

    def test_area_same(self):
        res = rectangle.area(4, 4)
        self.assertEqual(res, 16)

    def test_area_ten(self):
        res = rectangle.area(10, 20)
        self.assertEqual(res, 200)

    def test_area_float(self):
        res = rectangle.area(2.5, 4.5)
        self.assertEqual(res, 11.25)

    def test_area_int_float(self):
        res = rectangle.area(3, 1.5)
        self.assertEqual(res, 4.5)

    def test_area_small(self):
        res = rectangle.area(0.001, 0.002)
        self.assertEqual(res, 0.000002)

    def test_area_big(self):
        res = rectangle.area(1000000, 1000000)
        self.assertEqual(res, 1000000000000)

    def test_area_zero(self):
        res = rectangle.area(0, 5)
        self.assertEqual(res, 0)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            rectangle.area(-5, 2)

    def test_area_negative_both(self):
        with self.assertRaises(ValueError):
            rectangle.area(-5, -2)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            rectangle.area("5", "2")

    def test_area_none(self):
        with self.assertRaises(TypeError):
            rectangle.area(None, 2)

    def test_perimeter_int(self):
        res = rectangle.perimeter(5, 2)
        self.assertEqual(res, 14)

    def test_perimeter_one(self):
        res = rectangle.perimeter(1, 1)
        self.assertEqual(res, 4)

    def test_perimeter_same(self):
        res = rectangle.perimeter(4, 4)
        self.assertEqual(res, 16)

    def test_perimeter_ten(self):
        res = rectangle.perimeter(10, 20)
        self.assertEqual(res, 60)

    def test_perimeter_float(self):
        res = rectangle.perimeter(2.5, 4.5)
        self.assertEqual(res, 14)

    def test_perimeter_int_float(self):
        res = rectangle.perimeter(3, 1.5)
        self.assertEqual(res, 9)

    def test_perimeter_small(self):
        res = rectangle.perimeter(0.001, 0.002)
        self.assertEqual(res, 0.006)

    def test_perimeter_big(self):
        res = rectangle.perimeter(1000000, 1000000)
        self.assertEqual(res, 4000000)

    def test_perimeter_zero(self):
        res = rectangle.perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-5, 2)

    def test_perimeter_negative_both(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-5, -2)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter("5", "2")

    def test_perimeter_none(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter(None, 2)


class TriangleTestCase(unittest.TestCase):
    def test_area_int(self):
        res = triangle.area(10, 5)
        self.assertEqual(res, 25)

    def test_area_one(self):
        res = triangle.area(1, 1)
        self.assertEqual(res, 0.5)

    def test_area_odd(self):
        res = triangle.area(3, 5)
        self.assertEqual(res, 7.5)

    def test_area_ten(self):
        res = triangle.area(10, 20)
        self.assertEqual(res, 100)

    def test_area_float(self):
        res = triangle.area(2.5, 4.0)
        self.assertEqual(res, 5)

    def test_area_int_float(self):
        res = triangle.area(4, 1.5)
        self.assertEqual(res, 3)

    def test_area_small(self):
        res = triangle.area(0.001, 0.002)
        self.assertEqual(res, 0.000001)

    def test_area_big(self):
        res = triangle.area(1000000, 1000000)
        self.assertEqual(res, 500000000000)

    def test_area_zero(self):
        res = triangle.area(0, 5)
        self.assertEqual(res, 0)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            triangle.area(-5, 2)

    def test_area_negative_both(self):
        with self.assertRaises(ValueError):
            triangle.area(-5, -2)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            triangle.area("5", "2")

    def test_area_none(self):
        with self.assertRaises(TypeError):
            triangle.area(None, 2)

    def test_perimeter_int(self):
        res = triangle.perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimeter_one(self):
        res = triangle.perimeter(1, 1, 1)
        self.assertEqual(res, 3)

    def test_perimeter_same(self):
        res = triangle.perimeter(5, 5, 5)
        self.assertEqual(res, 15)

    def test_perimeter_ten(self):
        res = triangle.perimeter(10, 20, 25)
        self.assertEqual(res, 55)

    def test_perimeter_float(self):
        res = triangle.perimeter(2.5, 3.5, 4.5)
        self.assertEqual(res, 10.5)

    def test_perimeter_small(self):
        res = triangle.perimeter(0.001, 0.001, 0.001)
        self.assertEqual(res, 0.003)

    def test_perimeter_big(self):
        res = triangle.perimeter(1000000, 1000000, 1000000)
        self.assertEqual(res, 3000000)

    def test_perimeter_zero(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(0, 0, 0)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_perimeter_negative_all(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, -4, -5)

    def test_perimeter_impossible(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 10)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("3", "4", "5")

    def test_perimeter_none(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(None, 4, 5)
