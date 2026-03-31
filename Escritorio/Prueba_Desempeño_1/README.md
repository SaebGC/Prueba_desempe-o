# Students Management System

This is a simple command-line to add students, show students list, search students, update student info and delete students.

---

## How to run

```bash
python main.py
```

Requires Python 3.x — no external libraries needed.


---

## Data structure

Each product is stored as a dictionary inside a list:

```python
inventory = [
    {"name": "Pimpek", "id": 586, "age": 13, "course/program": 7},
    {"name": "Kika", "id": 276, "age": 20, "course/program": "English"},
]
```

---

## Input validation

- **Name** — letters only, no numbers or symbols
- **id** — positive int number (e.g. `155`)
- **age** — positive int number (e.g. `13`)
- **program** — positive int number or str (e.g. `5`)
- **Menu option** — invalid entries show an error and re-prompt without closing the program

---

## Project structure

```
main.py       # Single file containing all logic
files.py # Here makes all the CSV files
students_program # Here is all the logic 
README.md     # This file
```

### Functions

| Function | Description |
|----------|-------------|
| `menu()` | Main loop — displays options and routes user input |
| `add_student()` | Validates and registers a new student |
| `show_students_list()` | Prints all students in the list |
| `search_student()` | Search all students in the list |
| `update_student_info()` | Update  all students info |
| `delete_students()` | Delete students in the list |



---

## Concepts applied

- `if / elif / else` — menu routing and input validation
- `while` — keeps the menu running and retries invalid inputs
- `for` — iterates over the students to display 
- `list` — stores all students
- `dict` — represents each individual product
- `try / except` — handles non-numeric inputs gracefully