
import time
from functools import wraps
from contextlib import contextmanager


# Decorator to measure function execution time
def timer(func):
    """Measure and print the execution time of a function."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            end = time.perf_counter()
            print(f"Execution time: {end - start:.4f} seconds")

    return wrapper


# Decorator to retry a function after failure
def retry(n):
    """Retry a function up to n attempts."""

    if n < 1:
        raise ValueError("Attempts must be at least 1")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, n + 1):
                try:
                    return func(*args, **kwargs)

                except Exception:
                    print(f"Attempt {attempt} failed")

                    if attempt == n:
                        print("All attempts failed!")
                        raise

                    time.sleep(1)

        return wrapper

    return decorator


# Context manager to log file operations
@contextmanager
def logged_file(filename, mode):
    """Open a file, log its operations, and close it safely."""

    with open(filename, mode, encoding="utf-8") as file:
        print(f"Opening file: {filename}")

        try:
            yield file
        finally:
            print(f"Closing file: {filename}")


# Function to generate a student report
@timer
@retry(3)
def generate_report(student_name, marks, filename="student_report.txt"):
    """Calculate student results and save the report."""

    # Check that marks are available
    if not marks:
        raise ValueError("Marks list cannot be empty")

    # Calculate total and percentage
    total = sum(marks)
    percentage = total / len(marks)

    # Assign a grade
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    else:
        grade = "D"

    # Create the report text
    report = (
        f"Student Name: {student_name}\n"
        f"Marks: {marks}\n"
        f"Total Marks: {total}\n"
        f"Percentage: {percentage:.2f}%\n"
        f"Grade: {grade}\n"
    )

    # Save the report to a file
    with logged_file(filename, "w") as file:
        file.write(report)

    print("Report saved successfully!")
    return report


# Run this section only when executing this file directly
if __name__ == "__main__":
    print("Hello bhai!")

    result = generate_report("Rahul", [85, 90, 78])
    print(result)
