print("=== Login ===")

while True:
    username = input("Enter username: ").strip()
    if username == "":
        print("Error: Username is required\n")
    else:
        break

while True:
    password = input("Enter password: ").strip()
    if password == "":
        print("Error: Password is required\n")
    else:
        break

while True:
    student_id = input("Enter student ID: ").strip()
    if student_id == "":
        print("Error: Student ID is required\n")
    else:
        break

print("\nLogin successful")


print("\n=== Borrow Book ===")

while True:
    book_id = input("Enter book ID: ").strip()
    if book_id == "":
        print("Error: Book ID is required\n")
    else:
        print("Book borrowed successfully")
        break
