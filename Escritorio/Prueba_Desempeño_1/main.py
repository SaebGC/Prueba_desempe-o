from os import path
from files import *
from students_program import *

students = []

def menu(): 
    while True: 
        print("=" * 28)
        print("STUDENTS MENU")
        print("=" * 28)
        print("1. Add student")
        print("2. Show student list")
        print("3. Search student")
        print("4. Update student info")
        print("5. Delete student")
        print("6. save CSV")
        print("7. Load CSV")
        print("8. Exit")
        print("=" * 28)

        option = input("Choose an option (1-6): ")

        if option == "1": # Add student
            name = input("Enter student name: ")
            try:
                id = int(input("Enter id: "))
                age = int(input("Enter age "))
                program = int(input("Enter course/program: "))
                if id or age or program:
                    print("Complete all the files")
                else:
                    add_student(students, name, id, age, program)
                    print("Student added")
            except ValueError:
                print("Invalid input")

        elif option =="2": # show student
            student = show_student(students)
            if not student:
                print("No students available")
            else:
                for p in student:
                    print("=" * 28)
                    print(f"Name: {p['name']}")
                    print(f"Id: {p['id']}")
                    print(f"Age: {p['Age']}")
                    print(f"Program: {p['Program']}")
                print("=" * 28)

        elif option == "3": # search student
            name = input("Student name to search: ")
            student = search_student(students, name)
            if student:
                print("Student found:",student)
            else:
                print("Student not found :(")
            
        elif option == "4": # update student info
            name = input("Student to update: ")
            try: 
                new_id = int(input("New id: "))
                new_age = int(input("New age: "))
                new_program = int(input("New program: "))
                if new_id or new_age or new_program:
                    print("Complete all files")
                else: 
                    updated = updated_student(students, name, new_id, new_age, new_program)
                    if updated:
                        print("Student updated")
                    else:
                        print("Student not found")
            except ValueError:
                print("Invalid input")
        
        elif option == "5": # delete student
            name = input("Student name to delete: ")
            deleted = delete_student(students, name)
            if deleted:
                print("Student deleted")
            else:
                print("Student not found")

        elif option == "6": # save CSV
            path = input("Enter CSV path to save: ")
            save_csv(students, path)

        elif option == "7": # load CSV
            path = input("Enter CSV path to load: ")
            load_csv(students, path)

        elif option == "8": # Exit
            input("Exiting program...")
            break

        else:
            print("Invalid option, try again")

if __name__=="__main__":
    menu()