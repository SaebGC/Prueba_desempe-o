"""
Here you can find all the logic
and CRUD operations : 
"""


def add_student(students, name, id, age, program):
    """
    Adds a new student to the students_program.

    Parameters:
        student (list): List of student dictionaries
        name (str): Student name
        id (int): Student Id
        age (int): Student age
        program: Student program

    Returns:
        None
    """
    student = {
        "name": name,
        "id": id,
        "age": age,
        "program": program
    }

    students.append(student)

def show_student(students):
    """
        Returns the full students list.

        Parameters:
            students (list): List of student dictionaries

        Returns:
        list: Students list
    """
    return students

def search_student(students, name):

    """
    Searches for a student by name.

    Parameters:
        students (list): List of student dictionaries
        name (str): student name to search

    Returns:
        dict or None: Found product or None if not found
    """
    for student in students:
        if student["name"].lower() == name.lower():
            return student
        return None

def updated_student(students, name, new_id=None, new_age=None, new_program=None):
    """
    Updates a student's id, age or program.

    Parameters:
        students (list): List of student dictionaries
        name (str): student name to update
        new_id (int, optional): New id
        new_age (int, optional): New age
        new_program (str): New program

    Returns:
        bool: True if updated, False if student not found
    """
    student = search_student(students, name)

    if student is None:
        return False
    
    if new_id is not None:
        student["id"] = new_id

    if new_age is not None:
        student["age"] = new_age

    if new_program is not None:
        student["program"] = new_program

    return True

def delete_student(students, name):
    """
    Deletes a student from students.

    Parameters:
        students (list): List of student dictionaries
        name (str): student name to delete

    Returns:
        bool: True if deleted, False if not found
    """
    student = search_student(students, name)

    if student is None:
        return False
    
    students.remove(student)
    return True