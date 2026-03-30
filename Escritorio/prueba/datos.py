def add_student(name, age, status, id): 
    """Adds a student to the register."""
    student = {"name": name, "age": age, "status": status, "ID": id,}
    student.append(student)

# Function to display the register
def show_register(register):
    """Displays all students."""
    if not register:
        print("Theres not students register.")
        return

    for p in register:
        print(f"{p['name']} | ${p['age']:.2f} | {p['status']} | {p['id']}")

# Function to search for a student by name
def search_student(register, name):
    """Searches for a student by name."""
    for p in register:
        if p["name"].lower() == name.lower():
            return p
    return None

# Function to update a student's name, age, status, and id
def update_student(register, new_name=None, new_age=None, new_status=None, new_id=None):
    """Updates a student."""
    register = add_student

    if not add_student:
        return False
    
    if new_name is not None:
        register["status"] = new_status

    if new_status is not None:
        register["status"] = new_status

    if new_age is not None:
        register["age"] = new_age

    if new_id is not None:
        register["id"] = new_id

    return True

# Function to delete a student by name
def delete_student(register, name):
    """Deletes a student."""
    register = search_student(register, name)

    if register:
        register.remove()
        return True
    return False

