import csv
from students_program import search_student # This is for can use search_student while fusing

def save_csv(students, path):
    if not students:
        print("Students are empty.")
        return
    try: 
        with open(path, "w", newline="") as file: # This is for write the file
            writer = csv.DictWriter(file, fieldnames=["name", "id", "age", "program"])
            writer.writeheader()
            writer.writerows(students)
        print(f"Students saved to {path}")
    except Exception as e:
        print(f"Error saving file: {e}")

def load_csv(students, path):
    try:
        with open(path, "r", newline="") as file: # This is for read the file
            reader = csv.DictReader(file) 
            loaded = []
            errors = 0
            for row in reader:
                try:
                    name = row["name"]
                    id = int(row["id"])
                    age = int(row["age"])
                    program = (row["program"])
                    if id < 0 or age < 0 or program:
                        errors += 1
                        continue
                    loaded.append({"name": name, "id": id, "age": age, "program": program})
                except:
                    errors += 1
 # Ask user overwrite or merge
        choice = input("Overwrite current inventory? (Y/N): ").strip().upper()
        if choice == "Y":
            students.clear()
            students.extend(loaded)
            print(f"Students overwritten. {len(loaded)} student loaded. {errors} rows skipped.")
        else:
            # Merge
            for item in loaded:
                existing = search_student(students, item["name"])
                if existing:
                    existing["id"] += item["id"]
                    existing["age"] = item["age"]
                    existing["program"] = item["program"]
                else:
                    students.append(item)
            print(f"Students merged. {len(loaded)} students loaded. {errors} rows skipped.")
    except FileNotFoundError:
        print("File not found.")
    except Exception as e:
        print(f"Error loading file: {e}")