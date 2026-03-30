from datos import *
from menu import *
# app.py - Main application for the cash register students system.
data=[]
# The main menu function controls the flow of the program, 
# allowing users to manage their registers and save/load data from CSV files. 
# It includes error handling to ensure a smooth user experience.

def menu():
    running = True

    while running:
        print("\n=== DATAS ===")
        print("1. Add")
        print("2. Register")
        print("3. Search")
        print("4. Update")
        print("5. Delete")
        print("7. Save CSV")
        print("8. Load CSV")
        print("9. Exit")

        option = input("Option: ")

        try:
            if option == "1":
                name = input("Name: ")
                age = float(input("Age: "))
                status =bool(input("Status: "))
                id = float(input("Number identity: "))
                add_student(data,name ,status,id)

            elif option == "2":
                show_register(name, age, status, id)

            elif option == "3":
                name = input("Search: ")
                p = search_student(data,name, status, id)
                print(p if p else "Not found")

            elif option == "4":
                name = input("Student to update: ")
                age = input("New age: ")
                status= input("New Status: ")
                id= input("New Id")

                update_student(
                    data,
                    name,
                    status,
                    id,
                    float(name) if name else None,
                    str(status) if status else None
                )

            elif option == "5":
                name = input("Delete: ")
                if delete_student(data, name):
                    print("Deleted")
                else:
                    print("Not found")

            elif option == "6":
                path = input("File path: ")
                save_csv(data, path)

            elif option == "7":
                path = input("File path: ")
                data, errors = load_csv(path)

                if data:
                    decision = input("Overwrite current register? (Y/N): ").lower()

                    if decision == "y":
                        data.clear()
                        data.extend(data)
                        print("Register replaced")
                    else:
                        for new in data:
                            existing = show_register(data, new["name"])
                            if existing:
                                existing["id"] += new["id"]
                                existing["age"] = new["age"]
                            else:
                                data.append(new)
                        print("Register merged")

                    print(f"Invalid rows skipped: {errors}")

            elif option == "8":
                running = False

            else:
                print("Invalid option")

        except Exception as e:
            print(f"Error: {e}")


menu()