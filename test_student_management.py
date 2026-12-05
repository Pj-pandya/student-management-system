import unittest
from student_management import calculate_result


class TestCalculateResult(unittest.TestCase):
    def test_calculates_total_percentage_and_grade(self):
        result = calculate_result([90, 80, 100])
        self.assertEqual(result["total"], 270)
        self.assertEqual(result["percentage"], 90)
        self.assertEqual(result["grade"], "A+")

    def test_failing_grade(self):
        self.assertEqual(calculate_result([30, 40])["grade"], "F")

    def test_rejects_marks_out_of_range(self):
        with self.assertRaises(ValueError):
            calculate_result([75, 101])

    def test_rejects_empty_marks(self):
        with self.assertRaises(ValueError):
            calculate_result([])



    
    def test_rejects_non_numeric_marks(self):
        with self.assertRaises(TypeError):
            calculate_result([75, "eighty"])







            
if __name__ == "__main__":
    unittest.main()
    
