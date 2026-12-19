from utils import books, issued_books
import datetime


def calculate_fine(late_days):
    """Progressive weekly fine: ₹10/day in week 1, ₹20 in week 2, ₹60 in week 3, then ₹60/day."""
    if late_days <= 0:
        return 0

    fine = 0
    for day in range(1, late_days + 1):
        week = (day - 1) // 7 + 1
        rate = 10 if week == 1 else 20 if week == 2 else 60
        fine += rate
    return fine


def return_book():
    book_name = input("Enter book name: ").strip().upper()

    if book_name not in issued_books:
        print("Book is not currently issued.")
        return

    record = issued_books[book_name]
    today = datetime.date.today()
    due_date = record["issue_date"] + datetime.timedelta(days=record["days"])
    late_days = max(0, (today - due_date).days)

    print(f"\nIssue Date: {record['issue_date']}")
    print(f"Due Date: {due_date}")
    print(f"Return Date: {today}")

    if late_days:
        fine = calculate_fine(late_days)
        print(f"Late by {late_days} day(s). Fine: ₹{fine}")
    else:
        print("Returned on time. No fine.")

    books[book_name]["available"] = True
    del issued_books[book_name]
    print("Book returned successfully.")
