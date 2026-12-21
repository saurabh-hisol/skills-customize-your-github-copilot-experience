import csv


def read_students(filename):
    """Read student names and scores from a CSV file."""
    students = []

    # TODO: Open the file and append dictionaries to students.

    return students


def summarize_students(students):
    """Calculate the student count, average, and highest-scoring student."""
    # TODO: Calculate the summary values.
    return None


def write_summary(filename, student_count, average_score, highest_name, highest_score):
    """Write the class summary to a text file."""
    # TODO: Open the output file and write the summary.


students = read_students("students.csv")

for student in students:
    print(f"{student['name']}: {student['score']}")

summary = summarize_students(students)

if summary:
    student_count, average_score, highest_name, highest_score = summary
    print(f"Average score: {average_score:.1f}")
    print(f"Highest score: {highest_score} ({highest_name})")
    write_summary(
        "class-summary.txt",
        student_count,
        average_score,
        highest_name,
        highest_score,
    )
