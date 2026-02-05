# Student Grade Management System

A console-based application for managing student records, courses, and grades, built using procedural programming in Python.

## Table of Contents
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Menu Options](#menu-options)
- [Data Structures](#data-structures)
- [File Formats](#file-formats)
- [Error Handling](#error-handling)
- [Examples](#examples)

## Features

### Student Management
- Add new students with ID, name, and email validation
- View all registered students
- Search for specific students by ID
- Update student information

### Course Management
- Add new courses with code, name, and credits
- View all available courses
- Enroll students in courses

### Grade Management
- Record grades for students in enrolled courses
- Calculate course averages across all students
- Calculate individual student GPAs
- Generate detailed student and course reports

### Data Persistence
- Save data to text files
- Load data from text files
- Export comprehensive grade reports to CSV

## Installation

### Standard Installation
```bash
# Navigate to the project directory
cd "AML Computer Assignment"

# Run the application
python grade_manager.py
```

### Optional: Using Virtual Environment (Recommended)
```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Linux/macOS:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Run the application
python grade_manager.py

# Deactivate when done
deactivate
```

## Usage

Run the program:
```bash
python grade_manager.py
```

The system will automatically attempt to load existing data from `data.txt` on startup.

## Menu Options

```
==============================================
   STUDENT GRADE MANAGEMENT SYSTEM
==============================================
  1. Add New Student
  2. View All Students
  3. Search Student
  4. Update Student Information
  5. Add New Course
  6. View All Courses
  7. Enroll Student in Course
  8. Record Grade
  9. Generate Student Report
 10. Generate Course Report
 11. Save Data to File
 12. Load Data from File
 13. Export to CSV
  0. Exit
==============================================
```

### Option Details

| Option | Description |
|--------|-------------|
| 1 | Add a new student with ID, name, and email |
| 2 | Display all students in the system |
| 3 | Search for a student by their ID |
| 4 | Update a student's name or email |
| 5 | Add a new course with code, name, and credits |
| 6 | Display all courses in the system |
| 7 | Enroll a student in a specific course |
| 8 | Record a grade (0-100) for a student in a course |
| 9 | Generate a detailed report for a specific student |
| 10 | Generate a detailed report for a specific course |
| 11 | Save all data to a text file |
| 12 | Load data from a text file |
| 13 | Export grades to a CSV file |
| 0 | Save and exit the program |

## Data Structures

### Students Dictionary
```python
students = {
    "S001": {
        "name": "John Doe",
        "email": "john@university.edu",
        "grades": {
            "CS101": [85.0, 90.0, 88.0],
            "MATH201": [92.0, 87.0]
        }
    }
}
```

### Courses Dictionary
```python
courses = {
    "CS101": {
        "name": "Introduction to Programming",
        "credits": 3
    }
}
```

## File Formats

### Data File (data.txt)
```
COURSES
CS101,Introduction to Programming,3
MATH201,Calculus I,4
STUDENTS
S001,John Doe,john@university.edu
GRADES,S001,CS101,85.0,90.0,88.0
GRADES,S001,MATH201,92.0,87.0
```

### CSV Export (grades_report.csv)
```csv
Student ID,Name,Email,Course Code,Course Name,Credits,Grades,Average,Letter Grade,GPA
S001,John Doe,john@university.edu,CS101,Introduction to Programming,3,85.0; 90.0; 88.0,87.67,B,3.57
```

## Error Handling

The system includes comprehensive error handling for:

### Input Validation
- **Email Validation**: Checks for valid email format (contains @ and domain with .)
- **Grade Validation**: Ensures grades are numeric values between 0 and 100
- **Empty Input**: Prevents empty student IDs, names, and course codes
- **Duplicate Prevention**: Prevents duplicate student IDs and course codes

### File Operations
- Handles missing files gracefully
- Catches and reports file I/O errors
- Validates data format when loading files

### User Input
- Handles invalid menu choices
- Catches keyboard interrupts (Ctrl+C)
- Provides clear error messages for all operations

## Examples

### Adding a Student
```
--- Add New Student ---
Enter student ID: S006
Enter student name: Mary Johnson
Enter student email: mary@university.edu
Student Mary Johnson added successfully!
```

### Recording a Grade
```
--- Record Grade ---
Enter student ID: S001
Student's enrolled courses:
  - CS101
  - MATH201
Enter course code: CS101
Enter grade (0-100): 95
Grade 95.0 recorded for S001 in CS101!
```

### Student Report
```
============================================================
              STUDENT GRADE REPORT
============================================================
Student ID    : S001
Name          : John Doe
Email         : john@university.edu
------------------------------------------------------------
Course       Course Name          Credits  Avg      Grade
------------------------------------------------------------
CS101        Introduction to Pro  3        87.67    B
MATH201      Calculus I           4        91.33    A
------------------------------------------------------------
Overall GPA: 3.57
============================================================
```

### Course Report
```
============================================================
              COURSE GRADE REPORT
============================================================
Course Code   : CS101
Course Name   : Introduction to Programming
Credits       : 3
------------------------------------------------------------
Student ID   Name                 Grades          Average    Grade
------------------------------------------------------------
S001         John Doe             85, 90, 88      87.67      B
S002         Jane Smith           78, 82, 85      81.67      B
S004         Alice Williams       95, 92, 98      95.00      A
------------------------------------------------------------
Total Students Enrolled: 3
Course Average: 88.11
============================================================
```

## Grading Scale

| Average | Letter Grade | Grade Points |
|---------|--------------|--------------|
| 90-100  | A            | 4.0          |
| 80-89   | B            | 3.0          |
| 70-79   | C            | 2.0          |
| 60-69   | D            | 1.0          |
| 0-59    | F            | 0.0          |

## GPA Calculation

GPA is calculated using the weighted average formula:
```
GPA = Σ(Grade Points × Credits) / Σ(Credits)
```

## Learning Objectives Demonstrated

This project demonstrates proficiency in:

- ✅ Variables and data types
- ✅ Strings and string manipulation
- ✅ Console input/output operations
- ✅ Conditional statements (if/elif/else)
- ✅ Loops (while, for)
- ✅ Lists and list operations
- ✅ Dictionaries and dictionary operations
- ✅ Functions with parameters and return values
- ✅ File handling (reading/writing CSV and text files)
- ✅ Error handling with try-except blocks

## Project Files

```
AML Computer Assignment/
├── grade_manager.py      # Main application script
├── data.txt              # Sample data file
├── grades_report.csv     # Sample CSV export
└── README.md             # This documentation
```

## Author

Student Grade Management System - AML Computer Assignment

## License

This project is for educational purposes.
