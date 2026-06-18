# Student Grade Calculator
# This program manages student records, calculates averages and letter grades,
# displays records and statistics, and saves/loads data from a text file.

DATA_FILE = 'student_grades.txt'


def load_records(filename):
    """Load student records from a pipe-delimited file."""
    records = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split('|')
                if len(parts) != 7:
                    print(f"Warning: Skipping invalid line {line_number} in file.")
                    continue
                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    record = {
                        'name': name,
                        'id': student_id,
                        'test1': float(test1),
                        'test2': float(test2),
                        'test3': float(test3),
                        'average': float(average),
                        'grade': grade,
                    }
                    records.append(record)
                except ValueError:
                    print(f"Warning: Skipping line {line_number} due to invalid numeric values.")
    except FileNotFoundError:
        print(f"No existing data file found. Starting with an empty record list.")
    except IOError as error:
        print(f"Error loading records: {error}")
    return records


def save_records(filename, records):
    """Save student records to a pipe-delimited text file."""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for student in records:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
        print(f"Saved {len(records)} student record(s) to '{filename}'.")
    except IOError as error:
        print(f"Error saving records: {error}")


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return round((test1 + test2 + test3) / 3, 2)


def calculate_letter_grade(average):
    """Return a letter grade based on the average score."""
    if average >= 90:
        return 'A'
    if average >= 80:
        return 'B'
    if average >= 70:
        return 'C'
    if average >= 60:
        return 'D'
    return 'F'


def get_float_input(prompt):
    """Prompt until the user enters a valid float."""
    while True:
        value = input(prompt).strip()
        if value == '':
            print("Please enter a value.")
            continue
        try:
            return float(value)
        except ValueError:
            print("Invalid number. Please enter a valid numeric score.")


def add_student(records):
    """Add a new student record to the list."""
    print("\nAdd New Student Record")
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be blank.")
        return
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be blank.")
        return
    test1 = get_float_input("Enter Test 1 score: ")
    test2 = get_float_input("Enter Test 2 score: ")
    test3 = get_float_input("Enter Test 3 score: ")
    average = calculate_average(test1, test2, test3)
    grade = calculate_letter_grade(average)
    record = {
        'name': name,
        'id': student_id,
        'test1': test1,
        'test2': test2,
        'test3': test3,
        'average': average,
        'grade': grade,
    }
    records.append(record)
    print(f"Record added for {name}. Average = {average:.2f}, Grade = {grade}")


def display_students(records):
    """Display all student records in a formatted table."""
    if not records:
        print("\nNo student records to display.")
        return
    print("\nStudent Records")
    header = (
        f"{'Name':<20} {'ID':<12} {'Test 1':>7} {'Test 2':>7} "
        f"{'Test 3':>7} {'Average':>9} {'Grade':>7}"
    )
    print(header)
    print('-' * len(header))
    for student in records:
        print(
            f"{student['name']:<20} {student['id']:<12} "
            f"{student['test1']:7.2f} {student['test2']:7.2f} "
            f"{student['test3']:7.2f} {student['average']:9.2f} {student['grade']:>7}"
        )


def display_statistics(records):
    """Show class statistics for the current student records."""
    if not records:
        print("\nNo student records available for statistics.")
        return
    averages = [student['average'] for student in records]
    class_average = sum(averages) / len(averages)
    highest = max(averages)
    lowest = min(averages)
    grade_counts = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
    for student in records:
        grade_counts[student['grade']] = grade_counts.get(student['grade'], 0) + 1

    print("\nClass Statistics")
    print(f"Total students: {len(records)}")
    print(f"Class average: {class_average:.2f}")
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average: {lowest:.2f}")
    print("Grade distribution:")
    for grade in ['A', 'B', 'C', 'D', 'F']:
        print(f"  {grade}: {grade_counts.get(grade, 0)}")


def search_student(records):
    """Search for student records by name, case-insensitive."""
    if not records:
        print("\nNo records available to search.")
        return
    search_name = input("Enter the student name to search: ").strip().lower()
    if not search_name:
        print("Search name cannot be blank.")
        return
    matches = [student for student in records if search_name in student['name'].lower()]
    if not matches:
        print(f"No student found matching '{search_name}'.")
        return
    print(f"\nFound {len(matches)} matching record(s):")
    header = (
        f"{'Name':<20} {'ID':<12} {'Test 1':>7} {'Test 2':>7} "
        f"{'Test 3':>7} {'Average':>9} {'Grade':>7}"
    )
    print(header)
    print('-' * len(header))
    for student in matches:
        print(
            f"{student['name']:<20} {student['id']:<12} "
            f"{student['test1']:7.2f} {student['test2']:7.2f} "
            f"{student['test3']:7.2f} {student['average']:9.2f} {student['grade']:>7}"
        )


def display_menu():
    """Show the main menu options."""
    print("\nStudent Grade Calculator")
    print("1. Add new student record")
    print("2. Display all student records")
    print("3.Search for a student by name")
    print("4. Display class statistics")
    print("5. Save records to file")
    print("ESC. Exit program")


def main():
    records = load_records(DATA_FILE)
    while True:
        display_menu()
        choice = input("Choose an option (1-5 or ESC to exit): ").strip()
        if choice == '\x1b':
            print("Escape pressed. Exiting program...")
            break
        if choice == '1':
            add_student(records)
        elif choice == '2':
            display_students(records)
        elif choice == '3':
            search_student(records)
        elif choice == '4':
            display_statistics(records)
        elif choice == '5':
            save_records(DATA_FILE, records)
        elif choice.lower() in ('q', 'exit'):
            print("Exiting program...")
            break
        else:
            print("Invalid selection. Please choose a valid menu option.")
    save_records(DATA_FILE, records)
    print("Goodbye!")


if __name__ == '__main__':
    main()
