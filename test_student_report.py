
import os
import tempfile
import unittest
from io import StringIO
from contextlib import redirect_stdout
from unittest.mock import patch

from student_report import (
    timer,
    retry,
    logged_file,
    generate_report,
)


# Test all student report features
class TestStudentReport(unittest.TestCase):
    """Test decorators, context manager, and report generation."""

    # Test that timer returns the correct result
    def test_timer_returns_result(self):
        @timer
        def add(a, b):
            return a + b

        output = StringIO()

        with redirect_stdout(output):
            result = add(2, 3)

        self.assertEqual(result, 5)
        self.assertIn("Execution time:", output.getvalue())

    # Test that retry succeeds after failures
    def test_retry_succeeds_after_failures(self):
        attempts = []

        @retry(3)
        def temporary_task():
            attempts.append(1)

            if len(attempts) < 3:
                raise ValueError("Temporary error")

            return "Success"

        with patch("student_report.time.sleep"):
            result = temporary_task()

        self.assertEqual(result, "Success")
        self.assertEqual(len(attempts), 3)

    # Test that retry raises an error after all attempts
    def test_retry_raises_after_all_attempts(self):
        @retry(2)
        def failing_task():
            raise ValueError("Task failed")

        with patch("student_report.time.sleep"):
            with self.assertRaises(ValueError):
                failing_task()

    # Test file writing and automatic closing
    def test_logged_file_writes_and_closes(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "test.txt")

            with logged_file(path, "w") as file:
                file.write("Hello student")
                saved_file = file

            # Check that the file is closed
            self.assertTrue(saved_file.closed)

            # Check that the content was saved
            with open(path, "r", encoding="utf-8") as file:
                self.assertEqual(file.read(), "Hello student")

    # Test student report generation
    def test_generate_report(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "report.txt")
            output = StringIO()

            with redirect_stdout(output):
                report = generate_report(
                    "Rahul",
                    [85, 90, 78],
                    path
                )

            self.assertIn("Student Name: Rahul", report)
            self.assertIn("Total Marks: 253", report)
            self.assertIn("Percentage: 84.33%", report)
            self.assertIn("Grade: A", report)

            # Check the saved report
            with open(path, "r", encoding="utf-8") as file:
                saved_report = file.read()

            self.assertEqual(saved_report, report)

    # Test that empty marks raise an error
    def test_empty_marks_raises_error(self):
        with patch("student_report.time.sleep"):
            with self.assertRaises(ValueError):
                generate_report("Rahul", [])


# Run tests when this file is executed directly
if __name__ == "__main__":
    unittest.main()
