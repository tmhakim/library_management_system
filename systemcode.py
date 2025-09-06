import csv
import os

# File paths
BOOKS_FILE = "books.csv"
STUDENTS_FILE = "students.csv"
ISSUED_FILE = "issued_books.csv"

# ------------------ Helper Functions ------------------

def load_csv(file_path):
    """Load CSV file into a dictionary"""
    data = {}
    if os.path.exists(file_path):
        with open(file_path, newline='') as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    data[row[0]] = row[1]
    return data

def save_csv(file_path, data):
    """Save dictionary into CSV file"""
    with open(file_path, 'w', newline='') as f:
        writer = csv.writer(f)
        for key, value in data.items():
            writer.writerow([key, value])

# ------------------ Load Data ------------------

books = load_csv(BOOKS_FILE)        # {book_id: book_title}
students = load_csv(STUDENTS_FILE)  # {student_id: student_name}
issued_books = load_csv(ISSUED_FILE)  # {book_id: student_id}

# ------------------ Functions ------------------

def show_menu():
    print("\n--- Library Management ---")
    print("1. Add Book")
    print("2. Add Student")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. View Issued Books")
    print("6. Search Book")
    print("7. Search Student")
    print("8. Exit")

def add_book():
    book_id = input("Enter Book ID: ")
    if book_id in books:
        print("Book ID already exists.")
        return
    title = input("Enter Book Title: ")
    books[book_id] = title
    save_csv(BOOKS_FILE, books)
    print(f"Book '{title}' added successfully.")

def add_student():
    student_id = input("Enter Student ID: ")
    if student_id in students:
        print("Student ID already exists.")
        return
    name = input("Enter Student Name: ")
    students[student_id] = name
    save_csv(STUDENTS_FILE, students)
    print(f"Student '{name}' added successfully.")

def issue_book():
    book_id = input("Enter Book ID to issue: ")
    if book_id not in books:
        print("Book not found.")
        return
    if book_id in issued_books:
        print("Book is already issued.")
        return
    student_id = input("Enter Student ID: ")
    if student_id not in students:
        print("Student not found.")
        return
    issued_books[book_id] = student_id
    save_csv(ISSUED_FILE, issued_books)
    print(f"Book '{books[book_id]}' issued to {students[student_id]}.")

def return_book():
    book_id = input("Enter Book ID to return: ")
    if book_id not in issued_books:
        print("Book is not issued.")
        return
    student_id = issued_books.pop(book_id)
    save_csv(ISSUED_FILE, issued_books)
    print(f"Book '{books[book_id]}' returned by {students[student_id]}.")

def view_issued_books():
    if not issued_books:
        print("No books are currently issued.")
        return
    print("\n--- Issued Books ---")
    for book_id, student_id in issued_books.items():
        print(f"{books[book_id]} (Book ID: {book_id}) -> {students[student_id]} (Student ID: {student_id})")

def search_book():
    query = input("Enter book title or ID to search: ").lower()
    found = False
    print("\n--- Search Results ---")
    for book_id, title in books.items():
        if query in book_id.lower() or query in title.lower():
            status = "Issued" if book_id in issued_books else "Available"
            print(f"{title} (ID: {book_id}) - {status}")
            found = True
    if not found:
        print("No books found matching your query.")

def search_student():
    query = input("Enter student name or ID to search: ").lower()
    found = False
    print("\n--- Search Results ---")
    for student_id, name in students.items():
        if query in student_id.lower() or query in name.lower():
            print(f"{name} (ID: {student_id})")
            found = True
    if not found:
        print("No students found matching your query.")

# ------------------ Main Loop ------------------

while True:
    show_menu()
    choice = input("Enter your choice (1-8): ")
    if choice == "1":
        add_book()
    elif choice == "2":
        add_student()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        view_issued_books()
    elif choice == "6":
        search_book()
    elif choice == "7":
        search_student()
    elif choice == "8":
        print("Exiting Library Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1-8.")
