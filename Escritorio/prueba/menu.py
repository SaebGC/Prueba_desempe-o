import csv

# archivos.py - Functions for saving and loading inventory data in CSV format.
def save_csv(register, path, include_header=True):
    """Saves Data to CSV."""
    if not register:
        print("No data to save.")
        return

    try:
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if include_header:
                writer.writerow(["name", "age", "status, id"])

            for p in register:
                writer.writerow([p["name"], p["age"], p["status"], p["id"]])

        print(f"register saved to: {path}")

    except Exception as e:
        print(f"Error saving file: {e}")

# Function to load data from CSV
def load_csv(path):
    """Loads data from CSV."""
    register = []
    errors = 0
# The function reads a CSV file, validates the data, and populates the inventory list. It counts invalid rows and returns both the inventory and the error count.
    try:
        with open(path, "r", encoding="utf-8") as file:
            reader = csv.reader(file)

            header = next(reader)
            if header != ["name", "age", "status, id"]:
                print("Invalid header.")
                return [], 0

            for row in reader:
                try:
                    if len(row) != 3:
                        raise ValueError

                    name = row[0]
                    age = int(row[1])
                    status = str(row[2])
                    id = int(row[3])

            
                    if age < 0 or age < 0:
                        raise ValueError

                    register.append({
                        "name": name,
                        "age": age,
                        "status": status
                    })

                except:
                    errors += 1

        return register, errors

    except FileNotFoundError:
        print("File not found.")
    except Exception as e:
        print(f"Error reading file: {e}")

    return [], 0