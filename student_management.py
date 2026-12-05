"""Simple command-line student marks manager."""

def calculate_result(marks):
    """Return total, percentage, and grade for a list of marks."""
    if not marks:
        raise ValueError("At least one subject mark is required.")
    if any(not isinstance(mark, (int, float)) for mark in marks):
        raise TypeError("Marks must be numbers.")
    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Each mark must be between 0 and 100.")

    total = sum(marks)
    percentage = total / len(marks)
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    return {"total": total, "percentage": percentage, "grade": grade}


def main():
    print("=== Student Marks Calculator ===")
    name = input("Student name: ").strip()
    if not name:
        print("Error: student name cannot be empty.")
        return

    marks = []
    for subject in ("Python", "DBMS", "Networking"):
        try:
            mark = float(input(f"Enter {subject} marks (0-100): "))
            if not 0 <= mark <= 100:
                raise ValueError
            marks.append(mark)
        except ValueError:
            print("Error: enter a valid number from 0 to 100.")
            return

    result = calculate_result(marks)
    print(f"\nStudent: {name}")
    print(f"Total: {result['total']:.2f}/300")
    print(f"Percentage: {result['percentage']:.2f}%")
    print(f"Grade: {result['grade']}")


if __name__ == "__main__":
    main()
