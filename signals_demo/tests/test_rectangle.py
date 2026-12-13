from django.test import SimpleTestCase

from rectangle import Rectangle


class RectangleTests(SimpleTestCase):
    def test_iteration_order_and_format(self):
        self.assertEqual(list(Rectangle(10, 5)), [{"length": 10}, {"width": 5}])

    def test_can_iterate_more_than_once(self):
        rect = Rectangle(3, 4)
        self.assertEqual(list(rect), list(rect))

    def test_rejects_non_integers(self):
        with self.assertRaises(TypeError):
            Rectangle(1.5, 2)
