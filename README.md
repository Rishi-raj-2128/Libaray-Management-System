# Library Management System

A Python command-line application for managing a small library catalogue, issuing books, returning books, and calculating overdue fines.

## Features
- Add books and prevent duplicate titles.
- Display each book's availability.
- Issue an available book to a student with an issue date and borrowing period.
- Return issued books and calculate late fines.
- Prevent issuing unavailable books or returning books without an active issue record.

## Tech stack
Python 3 and the standard-library datetime module.

## Structure
- main.py — menu and application entry point
- add_books.py — add a book
- show_books.py — display the catalogue
- issued_books.py — issue a book and record issue details
- return_books.py — process returns and calculate fines
- utils.py — shared in-memory book and issue records

## Run
Install Python 3, clone the repository, open a terminal in the project folder, and run: python main.py

## Limitations
Records are held in Python dictionaries and reset when the program exits. Persistent storage and a database are not implemented. This is an educational console project, not a production library system.

## Learning outcomes
Python functions, modules, dictionaries, loops, conditionals, date calculations, and command-line input.