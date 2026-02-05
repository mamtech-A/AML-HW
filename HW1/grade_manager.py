"""
Student Grade Management System
A console-based application for managing student records, courses, and grades.
Demonstrates core Python principles using procedural programming.
"""

import csv
import os
import re

# ==================== DATA STRUCTURES ====================
# Students dictionary: key = student_id, value = dict with student details
students = {}

# Courses dictionary: key = course_code, value = dict with course details
courses = {}


# ==================== VALIDATION FUNCTIONS ====================

def validate_email(email):
    """
    Validate email format.
    Email should contain @ symbol followed by a mail-server name with a dot.
    
    Args:
        email (str): Email address to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    # Pattern: something@something.something
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_grade(grade):
    """
    Validate that grade is a float between 0 and 100.
    
    Args:
        grade: Grade value to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        grade_float = float(grade)
        return 0 <= grade_float <= 100
    except (ValueError, TypeError):
        return False


# ==================== STUDENT MANAGEMENT FUNCTIONS ====================

def add_student(students, student_id, name, email):
    """
    Add a new student to the system.
    
    Args:
        students (dict): Students dictionary
        student_id (str): Unique student ID
        name (str): Student's full name
        email (str): Student's email address
        
    Returns:
        bool: True if successful, False otherwise
    """
    if student_id in students:
        print("Error: Student ID already exists!")
        return False
    
    if not validate_email(email):
        print("Error: Invalid email format!")
        return False
    
    if not student_id.strip():
        print("Error: Student ID cannot be empty!")
        return False
    
    if not name.strip():
        print("Error: Student name cannot be empty!")
        return False
    
    students[student_id] = {
        "name": name,
        "email": email,
        "grades": {}  # Empty dictionary for grades
    }
    print(f"Student {name} added successfully!")
    return True


def display_all_students(students):
    """
    Display all students in the system.
    
    Args:
        students (dict): Students dictionary
    """
    if not students:
        print("No students found in the system.")
        return
    
    print("\n" + "=" * 70)
    print(f"{'Student ID':<12} {'Name':<25} {'Email':<30}")
    print("=" * 70)
    
    for student_id, info in students.items():
        print(f"{student_id:<12} {info['name']:<25} {info['email']:<30}")
    
    print("=" * 70)
    print(f"Total students: {len(students)}")


def search_student(students, student_id):
    """
    Search for a specific student by ID.
    
    Args:
        students (dict): Students dictionary
        student_id (str): Student ID to search for
        
    Returns:
        dict or None: Student information if found, None otherwise
    """
    if student_id in students:
        student = students[student_id]
        print("\n" + "=" * 50)
        print("STUDENT FOUND")
        print("=" * 50)
        print(f"Student ID: {student_id}")
        print(f"Name: {student['name']}")
        print(f"Email: {student['email']}")
        print(f"Enrolled Courses: {len(student['grades'])}")
        
        if student['grades']:
            print("\nEnrolled Courses and Grades:")
            for course_code, grades in student['grades'].items():
                if grades:
                    avg = sum(grades) / len(grades)
                    print(f"  - {course_code}: {grades} (Avg: {avg:.2f})")
                else:
                    print(f"  - {course_code}: No grades recorded")
        print("=" * 50)
        return student
    else:
        print(f"Student with ID '{student_id}' not found.")
        return None


def update_student(students, student_id, new_name, new_email):
    """
    Update student information.
    
    Args:
        students (dict): Students dictionary
        student_id (str): Student ID to update
        new_name (str): New name (or empty to keep current)
        new_email (str): New email (or empty to keep current)
        
    Returns:
        bool: True if successful, False otherwise
    """
    if student_id not in students:
        print(f"Error: Student with ID '{student_id}' not found.")
        return False
    
    # Update name if provided
    if new_name.strip():
        students[student_id]["name"] = new_name
    
    # Update email if provided and valid
    if new_email.strip():
        if validate_email(new_email):
            students[student_id]["email"] = new_email
        else:
            print("Error: Invalid email format. Email not updated.")
            return False
    
    print(f"Student {student_id} updated successfully!")
    return True


# ==================== COURSE MANAGEMENT FUNCTIONS ====================

def add_course(courses, course_code, course_name, credits):
    """
    Add a new course to the system.
    
    Args:
        courses (dict): Courses dictionary
        course_code (str): Unique course code
        course_name (str): Course name
        credits (int): Number of credits
        
    Returns:
        bool: True if successful, False otherwise
    """
    if course_code in courses:
        print("Error: Course code already exists!")
        return False
    
    if not course_code.strip():
        print("Error: Course code cannot be empty!")
        return False
    
    if not course_name.strip():
        print("Error: Course name cannot be empty!")
        return False
    
    try:
        credits = int(credits)
        if credits <= 0:
            print("Error: Credits must be a positive integer!")
            return False
    except ValueError:
        print("Error: Credits must be a valid integer!")
        return False
    
    courses[course_code] = {
        "name": course_name,
        "credits": credits
    }
    print(f"Course {course_name} ({course_code}) added successfully!")
    return True


def display_all_courses(courses):
    """
    Display all courses in the system.
    
    Args:
        courses (dict): Courses dictionary
    """
    if not courses:
        print("No courses found in the system.")
        return
    
    print("\n" + "=" * 60)
    print(f"{'Course Code':<12} {'Course Name':<35} {'Credits':<10}")
    print("=" * 60)
    
    for course_code, info in courses.items():
        print(f"{course_code:<12} {info['name']:<35} {info['credits']:<10}")
    
    print("=" * 60)
    print(f"Total courses: {len(courses)}")


def get_course_credits(courses, course_code):
    """
    Get the credits for a specific course.
    
    Args:
        courses (dict): Courses dictionary
        course_code (str): Course code to look up
        
    Returns:
        int or None: Credits if found, None otherwise
    """
    if course_code in courses:
        return courses[course_code]["credits"]
    else:
        print(f"Course '{course_code}' not found.")
        return None


# ==================== GRADE MANAGEMENT FUNCTIONS ====================

def enroll_student(students, student_id, course_code):
    """
    Enroll a student in a course.
    
    Args:
        students (dict): Students dictionary
        student_id (str): Student ID
        course_code (str): Course code to enroll in
        
    Returns:
        bool: True if successful, False otherwise
    """
    if student_id not in students:
        print(f"Error: Student '{student_id}' not found.")
        return False
    
    if course_code in students[student_id]["grades"]:
        print(f"Error: Student is already enrolled in {course_code}!")
        return False
    
    students[student_id]["grades"][course_code] = []
    print(f"Student {student_id} enrolled in {course_code} successfully!")
    return True


def record_grade(students, student_id, course_code, grade):
    """
    Record a grade for a student in a course.
    
    Args:
        students (dict): Students dictionary
        student_id (str): Student ID
        course_code (str): Course code
        grade (float): Grade to record
        
    Returns:
        bool: True if successful, False otherwise
    """
    if student_id not in students:
        print(f"Error: Student '{student_id}' not found.")
        return False
    
    if course_code not in students[student_id]["grades"]:
        print(f"Error: Student is not enrolled in {course_code}!")
        return False
    
    if not validate_grade(grade):
        print("Error: Grade must be a number between 0 and 100!")
        return False
    
    students[student_id]["grades"][course_code].append(float(grade))
    print(f"Grade {grade} recorded for {student_id} in {course_code}!")
    return True


def calculate_course_average(students, course_code):
    """
    Calculate the average grade for a course across all students.
    
    Args:
        students (dict): Students dictionary
        course_code (str): Course code
        
    Returns:
        float or None: Course average or None if no grades
    """
    all_grades = []
    
    for student_id, student_info in students.items():
        if course_code in student_info["grades"]:
            all_grades.extend(student_info["grades"][course_code])
    
    if all_grades:
        return sum(all_grades) / len(all_grades)
    return None


def convert_to_letter_grade(average):
    """
    Convert numeric average to letter grade.
    
    Args:
        average (float): Numeric average
        
    Returns:
        str: Letter grade (A, B, C, D, or F)
    """
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'


def convert_to_grade_points(letter_grade):
    """
    Convert letter grade to grade points.
    
    Args:
        letter_grade (str): Letter grade
        
    Returns:
        float: Grade points (A=4, B=3, C=2, D=1, F=0)
    """
    grade_points = {
        'A': 4.0,
        'B': 3.0,
        'C': 2.0,
        'D': 1.0,
        'F': 0.0
    }
    return grade_points.get(letter_grade, 0.0)


def calculate_student_gpa(students, courses, student_id):
    """
    Calculate GPA for a student.
    
    Args:
        students (dict): Students dictionary
        courses (dict): Courses dictionary
        student_id (str): Student ID
        
    Returns:
        float or None: GPA or None if student not found
    """
    if student_id not in students:
        return None
    
    total_points = 0
    total_credits = 0
    
    for course_code, grades in students[student_id]["grades"].items():
        if course_code in courses and grades:  # Check if course exists and has grades
            course_avg = sum(grades) / len(grades)
            letter_grade = convert_to_letter_grade(course_avg)
            grade_points = convert_to_grade_points(letter_grade)
            credits = courses[course_code]["credits"]
            
            total_points += grade_points * credits
            total_credits += credits
    
    return total_points / total_credits if total_credits > 0 else 0.0


# ==================== FILE OPERATIONS FUNCTIONS ====================

def save_data_to_file(students, courses, filename):
    """
    Save students and courses data to a file.
    
    Args:
        students (dict): Students dictionary
        courses (dict): Courses dictionary
        filename (str): File to save to
    """
    try:
        with open(filename, 'w') as file:
            # Save courses first
            file.write("COURSES\n")
            for course_code, course_info in courses.items():
                file.write(f"{course_code},{course_info['name']},{course_info['credits']}\n")
            
            # Save students and their grades
            file.write("STUDENTS\n")
            for student_id, student_info in students.items():
                file.write(f"{student_id},{student_info['name']},{student_info['email']}\n")
                
                # Save grades for this student
                for course_code, grades in student_info['grades'].items():
                    if grades:
                        grades_str = ','.join(map(str, grades))
                        file.write(f"GRADES,{student_id},{course_code},{grades_str}\n")
                    else:
                        file.write(f"GRADES,{student_id},{course_code}\n")
        
        print(f"Data saved successfully to '{filename}'!")
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False


def load_data_from_file(filename):
    """
    Load students and courses data from a file.
    
    Args:
        filename (str): File to load from
        
    Returns:
        tuple: (students dict, courses dict) or (None, None) on error
    """
    loaded_students = {}
    loaded_courses = {}
    
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Starting with empty data.")
        return loaded_students, loaded_courses
    
    try:
        with open(filename, 'r') as file:
            current_section = None
            
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                if line == "COURSES":
                    current_section = "COURSES"
                    continue
                elif line == "STUDENTS":
                    current_section = "STUDENTS"
                    continue
                
                if current_section == "COURSES":
                    parts = line.split(',')
                    if len(parts) >= 3:
                        course_code = parts[0]
                        course_name = parts[1]
                        credits = int(parts[2])
                        loaded_courses[course_code] = {
                            "name": course_name,
                            "credits": credits
                        }
                
                elif current_section == "STUDENTS":
                    if line.startswith("GRADES,"):
                        parts = line.split(',')
                        if len(parts) >= 3:
                            student_id = parts[1]
                            course_code = parts[2]
                            grades = [float(g) for g in parts[3:]] if len(parts) > 3 else []
                            
                            if student_id in loaded_students:
                                loaded_students[student_id]["grades"][course_code] = grades
                    else:
                        parts = line.split(',')
                        if len(parts) >= 3:
                            student_id = parts[0]
                            name = parts[1]
                            email = parts[2]
                            loaded_students[student_id] = {
                                "name": name,
                                "email": email,
                                "grades": {}
                            }
        
        print(f"Data loaded successfully from '{filename}'!")
        print(f"Loaded {len(loaded_students)} students and {len(loaded_courses)} courses.")
        return loaded_students, loaded_courses
    
    except Exception as e:
        print(f"Error loading data: {e}")
        return None, None


def export_grades_to_csv(students, courses, filename):
    """
    Export grades report to CSV file.
    
    Args:
        students (dict): Students dictionary
        courses (dict): Courses dictionary
        filename (str): CSV file to export to
    """
    try:
        with open(filename, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            
            # Write header
            writer.writerow(['Student ID', 'Name', 'Email', 'Course Code', 
                           'Course Name', 'Credits', 'Grades', 'Average', 
                           'Letter Grade', 'GPA'])
            
            for student_id, student_info in students.items():
                student_gpa = calculate_student_gpa(students, courses, student_id)
                
                if student_info['grades']:
                    for course_code, grades in student_info['grades'].items():
                        course_name = courses.get(course_code, {}).get('name', 'Unknown')
                        credits = courses.get(course_code, {}).get('credits', 0)
                        
                        if grades:
                            avg = sum(grades) / len(grades)
                            letter = convert_to_letter_grade(avg)
                            grades_str = '; '.join(map(str, grades))
                        else:
                            avg = 0
                            letter = 'N/A'
                            grades_str = 'No grades'
                        
                        writer.writerow([
                            student_id,
                            student_info['name'],
                            student_info['email'],
                            course_code,
                            course_name,
                            credits,
                            grades_str,
                            f"{avg:.2f}" if grades else 'N/A',
                            letter,
                            f"{student_gpa:.2f}" if student_gpa else 'N/A'
                        ])
                else:
                    # Student with no enrollments
                    writer.writerow([
                        student_id,
                        student_info['name'],
                        student_info['email'],
                        'N/A', 'N/A', 'N/A', 'N/A', 'N/A', 'N/A',
                        f"{student_gpa:.2f}" if student_gpa else '0.00'
                    ])
        
        print(f"Grades exported successfully to '{filename}'!")
        return True
    except Exception as e:
        print(f"Error exporting to CSV: {e}")
        return False


# ==================== REPORT GENERATION FUNCTIONS ====================

def generate_student_report(students, courses, student_id):
    """
    Generate a detailed report for a specific student.
    
    Args:
        students (dict): Students dictionary
        courses (dict): Courses dictionary
        student_id (str): Student ID
    """
    if student_id not in students:
        print(f"Error: Student '{student_id}' not found.")
        return
    
    student = students[student_id]
    gpa = calculate_student_gpa(students, courses, student_id)
    
    print("\n" + "=" * 60)
    print("              STUDENT GRADE REPORT")
    print("=" * 60)
    print(f"Student ID    : {student_id}")
    print(f"Name          : {student['name']}")
    print(f"Email         : {student['email']}")
    print("-" * 60)
    
    if student['grades']:
        print(f"{'Course':<12} {'Course Name':<20} {'Credits':<8} {'Avg':<8} {'Grade':<6}")
        print("-" * 60)
        
        for course_code, grades in student['grades'].items():
            course_name = courses.get(course_code, {}).get('name', 'Unknown')[:20]
            credits = courses.get(course_code, {}).get('credits', 0)
            
            if grades:
                avg = sum(grades) / len(grades)
                letter = convert_to_letter_grade(avg)
                print(f"{course_code:<12} {course_name:<20} {credits:<8} {avg:<8.2f} {letter:<6}")
            else:
                print(f"{course_code:<12} {course_name:<20} {credits:<8} {'N/A':<8} {'N/A':<6}")
        
        print("-" * 60)
        print(f"Overall GPA: {gpa:.2f}")
    else:
        print("No course enrollments found.")
    
    print("=" * 60)


def generate_course_report(students, courses, course_code):
    """
    Generate a detailed report for a specific course.
    
    Args:
        students (dict): Students dictionary
        courses (dict): Courses dictionary
        course_code (str): Course code
    """
    if course_code not in courses:
        print(f"Error: Course '{course_code}' not found.")
        return
    
    course = courses[course_code]
    course_avg = calculate_course_average(students, course_code)
    
    print("\n" + "=" * 60)
    print("              COURSE GRADE REPORT")
    print("=" * 60)
    print(f"Course Code   : {course_code}")
    print(f"Course Name   : {course['name']}")
    print(f"Credits       : {course['credits']}")
    print("-" * 60)
    
    # Find all students enrolled in this course
    enrolled_students = []
    for student_id, student_info in students.items():
        if course_code in student_info['grades']:
            enrolled_students.append((student_id, student_info))
    
    if enrolled_students:
        print(f"{'Student ID':<12} {'Name':<20} {'Grades':<15} {'Average':<10} {'Grade':<6}")
        print("-" * 60)
        
        for student_id, student_info in enrolled_students:
            grades = student_info['grades'][course_code]
            if grades:
                avg = sum(grades) / len(grades)
                letter = convert_to_letter_grade(avg)
                grades_str = ', '.join(map(lambda x: str(int(x) if x == int(x) else x), grades))
            else:
                avg = 0
                letter = 'N/A'
                grades_str = 'N/A'
            
            print(f"{student_id:<12} {student_info['name'][:20]:<20} {grades_str[:15]:<15} {avg:<10.2f} {letter:<6}")
        
        print("-" * 60)
        print(f"Total Students Enrolled: {len(enrolled_students)}")
        if course_avg:
            print(f"Course Average: {course_avg:.2f}")
    else:
        print("No students enrolled in this course.")
    
    print("=" * 60)


# ==================== UTILITY FUNCTIONS ====================

def display_menu():
    """Display the main menu."""
    print("\n" + "=" * 45)
    print("   STUDENT GRADE MANAGEMENT SYSTEM")
    print("=" * 45)
    print("  1. Add New Student")
    print("  2. View All Students")
    print("  3. Search Student")
    print("  4. Update Student Information")
    print("  5. Add New Course")
    print("  6. View All Courses")
    print("  7. Enroll Student in Course")
    print("  8. Record Grade")
    print("  9. Generate Student Report")
    print(" 10. Generate Course Report")
    print(" 11. Save Data to File")
    print(" 12. Load Data from File")
    print(" 13. Export to CSV")
    print("  0. Exit")
    print("=" * 45)


def get_integer_input(prompt, min_val=None, max_val=None):
    """
    Get and validate integer input from user.
    
    Args:
        prompt (str): Prompt to display
        min_val (int): Minimum allowed value (optional)
        max_val (int): Maximum allowed value (optional)
        
    Returns:
        int: Valid integer input
    """
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Error: Value must be at least {min_val}")
                continue
            if max_val is not None and value > max_val:
                print(f"Error: Value must be at most {max_val}")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid integer.")


def get_float_input(prompt, min_val=None, max_val=None):
    """
    Get and validate float input from user.
    
    Args:
        prompt (str): Prompt to display
        min_val (float): Minimum allowed value (optional)
        max_val (float): Maximum allowed value (optional)
        
    Returns:
        float: Valid float input
    """
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Error: Value must be at least {min_val}")
                continue
            if max_val is not None and value > max_val:
                print(f"Error: Value must be at most {max_val}")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid number.")


# ==================== MAIN PROGRAM ====================

def main():
    """Main function to run the Grade Management System."""
    global students, courses
    
    print("\n" + "*" * 50)
    print("  Welcome to the Student Grade Management System")
    print("*" * 50)
    
    # Try to load existing data
    default_file = "data.txt"
    loaded_students, loaded_courses = load_data_from_file(default_file)
    if loaded_students is not None:
        students = loaded_students
    if loaded_courses is not None:
        courses = loaded_courses
    
    while True:
        display_menu()
        
        try:
            choice = input("Enter your choice (0-13): ").strip()
            
            if choice == "1":
                # Add New Student
                print("\n--- Add New Student ---")
                student_id = input("Enter student ID: ").strip()
                name = input("Enter student name: ").strip()
                email = input("Enter student email: ").strip()
                add_student(students, student_id, name, email)
            
            elif choice == "2":
                # View All Students
                print("\n--- All Students ---")
                display_all_students(students)
            
            elif choice == "3":
                # Search Student
                print("\n--- Search Student ---")
                student_id = input("Enter student ID to search: ").strip()
                search_student(students, student_id)
            
            elif choice == "4":
                # Update Student Information
                print("\n--- Update Student Information ---")
                student_id = input("Enter student ID to update: ").strip()
                if student_id in students:
                    print(f"Current name: {students[student_id]['name']}")
                    print(f"Current email: {students[student_id]['email']}")
                    new_name = input("Enter new name (press Enter to keep current): ").strip()
                    new_email = input("Enter new email (press Enter to keep current): ").strip()
                    update_student(students, student_id, new_name, new_email)
                else:
                    print(f"Error: Student '{student_id}' not found.")
            
            elif choice == "5":
                # Add New Course
                print("\n--- Add New Course ---")
                course_code = input("Enter course code: ").strip()
                course_name = input("Enter course name: ").strip()
                credits = get_integer_input("Enter credits: ", min_val=1)
                add_course(courses, course_code, course_name, credits)
            
            elif choice == "6":
                # View All Courses
                print("\n--- All Courses ---")
                display_all_courses(courses)
            
            elif choice == "7":
                # Enroll Student in Course
                print("\n--- Enroll Student in Course ---")
                if not students:
                    print("No students in the system. Please add a student first.")
                elif not courses:
                    print("No courses in the system. Please add a course first.")
                else:
                    student_id = input("Enter student ID: ").strip()
                    if student_id in students:
                        display_all_courses(courses)
                        course_code = input("Enter course code to enroll in: ").strip()
                        if course_code in courses:
                            enroll_student(students, student_id, course_code)
                        else:
                            print(f"Error: Course '{course_code}' not found.")
                    else:
                        print(f"Error: Student '{student_id}' not found.")
            
            elif choice == "8":
                # Record Grade
                print("\n--- Record Grade ---")
                student_id = input("Enter student ID: ").strip()
                if student_id in students:
                    if students[student_id]['grades']:
                        print("Student's enrolled courses:")
                        for course in students[student_id]['grades'].keys():
                            print(f"  - {course}")
                        course_code = input("Enter course code: ").strip()
                        grade = get_float_input("Enter grade (0-100): ", min_val=0, max_val=100)
                        record_grade(students, student_id, course_code, grade)
                    else:
                        print("Student is not enrolled in any courses.")
                else:
                    print(f"Error: Student '{student_id}' not found.")
            
            elif choice == "9":
                # Generate Student Report
                print("\n--- Generate Student Report ---")
                student_id = input("Enter student ID: ").strip()
                generate_student_report(students, courses, student_id)
            
            elif choice == "10":
                # Generate Course Report
                print("\n--- Generate Course Report ---")
                if not courses:
                    print("No courses in the system.")
                else:
                    display_all_courses(courses)
                    course_code = input("Enter course code: ").strip()
                    generate_course_report(students, courses, course_code)
            
            elif choice == "11":
                # Save Data to File
                print("\n--- Save Data to File ---")
                filename = input(f"Enter filename (press Enter for '{default_file}'): ").strip()
                if not filename:
                    filename = default_file
                save_data_to_file(students, courses, filename)
            
            elif choice == "12":
                # Load Data from File
                print("\n--- Load Data from File ---")
                filename = input(f"Enter filename (press Enter for '{default_file}'): ").strip()
                if not filename:
                    filename = default_file
                loaded_s, loaded_c = load_data_from_file(filename)
                if loaded_s is not None and loaded_c is not None:
                    students = loaded_s
                    courses = loaded_c
            
            elif choice == "13":
                # Export to CSV
                print("\n--- Export to CSV ---")
                filename = input("Enter CSV filename (press Enter for 'grades_report.csv'): ").strip()
                if not filename:
                    filename = "grades_report.csv"
                if not filename.endswith('.csv'):
                    filename += '.csv'
                export_grades_to_csv(students, courses, filename)
            
            elif choice == "0":
                # Exit
                save_choice = input("Save data before exiting? (y/n): ").strip().lower()
                if save_choice == 'y':
                    save_data_to_file(students, courses, default_file)
                print("\nThank you for using the Student Grade Management System!")
                print("Goodbye!")
                break
            
            else:
                print("Invalid choice. Please enter a number between 0 and 13.")
        
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            continue
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            continue


if __name__ == "__main__":
    main()
