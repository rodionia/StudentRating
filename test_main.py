import unittest
from unittest.mock import patch
from main import students, read_points, show_rating, show_statistics
from io import StringIO


class TestStudentRating(unittest.TestCase):

    def test_student_count(self):
        self.assertEqual(len(students), 5)

    def test_average_points(self):
        average = sum(s["points"] for s in students) / len(students)
        self.assertAlmostEqual(average, 81.6)

    def test_valid_points(self):
        with patch("builtins.input", return_value="85"):
            self.assertEqual(read_points(), 85)

    def test_invalid_points(self):
        with patch("builtins.input", return_value="150"):
            self.assertIsNone(read_points())

    def test_rating(self):
        with patch("sys.stdout", new_callable=StringIO) as output:
            show_rating()
            self.assertIn("1. Сидорова Анна", output.getvalue())

    def test_statistics(self):
        with patch("sys.stdout", new_callable=StringIO) as output:
            show_statistics()
            self.assertIn("81.6", output.getvalue())


if __name__ == "__main__":
    unittest.main()