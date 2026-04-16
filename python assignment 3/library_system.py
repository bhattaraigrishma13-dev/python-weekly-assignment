"""
Program: library_system.py
Course: FODS
Assignment: 3(Question no.8)
Description: Basic library system with search, borrow, and return features using OOP and file handling.
"""

import os
print("Running from:", os.getcwd())
class Book:
    def __init__(self, book_id, title, status):
        self.book_id = book_id
        self.title = title
        self.status = status


class Library:

    def search_book(self, title):
        print("FULL PATH:", os.path.abspath("books.txt"))
        try:
            found = False
            with open("books.txt", "r") as file:
                for line in file:
                    data = line.strip().split(",")

                    if len(data) < 3:
                        continue

                    book_title = data[1].strip().lower()
                    search_title = title.strip().lower()

                    if search_title in book_title:
                        print("Book Found:", data[1], "| Status:", data[2])
                        found = True

            if not found:
                print("Book not found!")

        except FileNotFoundError:
            print("Error: books.txt not found!")

    def borrow_book(self, title):
        try:
            with open("books.txt", "r") as file:
                lines = file.readlines()

            found = False

            with open("books.txt", "w") as file:
                for line in lines:
                    data = line.strip().split(",")

                    if len(data) < 3:
                        file.write(line)
                        continue

                    if title.strip().lower() == data[1].strip().lower():
                        found = True
                        if data[2] == "available":
                            print("Book borrowed successfully!")
                            file.write(f"{data[0]},{data[1]},borrowed\n")
                        else:
                            print("Book is already borrowed!")
                            file.write(line)
                    else:
                        file.write(line)

            if not found:
                print("Book not found!")

        except FileNotFoundError:
            print("Error: books.txt not found!")

    def return_book(self, title):
        try:
            with open("books.txt", "r") as file:
                lines = file.readlines()

            found = False

            with open("books.txt", "w") as file:
                for line in lines:
                    data = line.strip().split(",")

                    if len(data) < 3:
                        file.write(line)
                        continue

                    if title.strip().lower() == data[1].strip().lower():
                        found = True
                        if data[2] == "borrowed":
                            print("Book returned successfully!")
                            file.write(f"{data[0]},{data[1]},available\n")
                        else:
                            print("Book was not borrowed!")
                            file.write(line)
                    else:
                        file.write(line)

            if not found:
                print("Book not found!")

        except FileNotFoundError:
            print("Error: books.txt not found!")


# ---------------- MAIN PROGRAM ----------------

lib = Library()

while True:
    print("\n1. Search Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Enter book name: ")
        lib.search_book(title)

    elif choice == "2":
        title = input("Enter book name: ")
        lib.borrow_book(title)

    elif choice == "3":
        title = input("Enter book name: ")
        lib.return_book(title)

    elif choice == "4":
        print("Exiting system")
        break

    else:
        print("Invalid choice! Try again.")