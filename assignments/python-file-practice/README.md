# 📘 Assignment: Python File Practice

## 🎯 Objective

Practice reading and writing files in Python by loading student records from a CSV file, processing the data, and saving a short summary.

## 📝 Tasks

### 🛠️ Read the Student Records

#### Description
Open `students.csv` and read each student's name and score into your Python program.

#### Requirements
Completed program should:

- Use Python's `csv` module to open `students.csv`.
- Read the header row and the student records.
- Print each student name and score in a clear format.
- Handle the file using `with open(...)`.

Example output:
```text
Mia: 88
Leo: 76
```

### 🛠️ Calculate a Class Summary

#### Description
Calculate simple statistics for the students in the CSV file.

#### Requirements
Completed program should:

- Convert every score to an integer.
- Calculate and print the average score.
- Print the highest score.
- Print the name of the student with the highest score.

Example output:
```text
Average score: 82.5
Highest score: 94 (Mia)
```

### 🛠️ Write a Summary File

#### Description
Create a new text file containing the class summary.

#### Requirements
Completed program should:

- Write the summary to `class-summary.txt`.
- Include the number of students, average score, and highest score.
- Print a confirmation message after the file is successfully written.

Example output file:
```text
Students: 4
Average score: 82.5
Highest score: 94 (Mia)
```
