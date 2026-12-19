from utils import books, issued_books
import datetime


def issue():
    book_name = input("Enter book name: ").strip().upper()

    if book_name not in books:
        print("Book not found.")
        return

    if not books[book_name]["available"]:
        print("Book already issued.")
        return

    student = input("Enter student name: ").strip()
    if not student:
        print("Student name cannot be empty.")
        return

    try:
        days = int(input("Enter number of days: "))
    except (ValueError, EOFError):
        print("Enter a valid number of days.")
        return

    if days <= 0:
        print("Borrowing period must be greater than zero.")
        return

    issue_date = datetime.date.today()
    issued_books[book_name] = {
        "student": student,
        "issue_date": issue_date,
        "days": days,
    }
    books[book_name]["available"] = False

    print(f"\nBook issued to {student}")
    print(f"Issue Date: {issue_date}")
    print(f"Return within {days} days")
    print("\nFine rules:")
    print("1st week → ₹10/day")
    print("2nd week → ₹20/day")
    print("3rd week → ₹60/day")
