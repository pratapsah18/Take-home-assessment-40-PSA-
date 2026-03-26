#docstring Question8
"""Program to implement a library management system using OOP."""

print(__doc__)
print()


class Book:
    def __init__(self):
        self.book_id = ""
        self.title = ""
        self.author = ""
        self.available = True

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        try:
            file = open("books.csv", "a")
            file.write(book.book_id + "," + book.title + "," + book.author + "," + str(book.available) + "\n")
            file.close()
            print("Book added successfully.")
        except:
            print("Error: Could not save book.")

    def show_books(self):
        try:
            file = open("books.csv", "r")
            print("\nLibrary Books:")
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                fields = line.split(",")
                if len(fields) < 4:
                    continue
                print("Book ID:", fields[0])
                print("Title:", fields[1])
                print("Author:", fields[2])
                print("Available:", fields[3])
                print("--------------------")
            file.close()
        except FileNotFoundError:
            print("Error: 'books.csv' file not found.")

    def borrow_book(self, book_id):
        found = False
        try:
            file = open("books.csv", "r")
            lines = file.readlines()
            file.close()
            file = open("books.csv", "w")
            for line in lines:
                line = line.strip()
                if line == "":
                    continue
                fields = line.split(",")
                if fields[0] == book_id:
                    found = True
                    if fields[3] == "True":
                        fields[3] = "False"
                        print("Book borrowed successfully.")
                    else:
                        print("Book is already borrowed.")
                file.write(",".join(fields) + "\n")
            file.close()
            if not found:
                print("Book ID not found.")
        except FileNotFoundError:
            print("Error: 'books.csv' file not found.")

    def return_book(self, book_id):
        found = False
        try:
            file = open("books.csv", "r")
            lines = file.readlines()
            file.close()
            file = open("books.csv", "w")
            for line in lines:
                line = line.strip()
                if line == "":
                    continue
                fields = line.split(",")
                if fields[0] == book_id:
                    found = True
                    if fields[3] == "False":
                        fields[3] = "True"
                        print("Book returned successfully.")
                    else:
                        print("Book was not borrowed.")
                file.write(",".join(fields) + "\n")
            file.close()
            if not found:
                print("Book ID not found.")
        except FileNotFoundError:
            print("Error: 'books.csv' file not found.")

    def search_book(self, title):
        found = False
        try:
            file = open("books.csv", "r")
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                fields = line.split(",")
                if len(fields) < 4:
                    continue
                if fields[1].lower() == title.lower():
                    print("Book Found!")
                    print("Book ID:", fields[0])
                    print("Title:", fields[1])
                    print("Author:", fields[2])
                    print("Available:", fields[3])
                    found = True
            file.close()
            if not found:
                print("Book not found.")
        except FileNotFoundError:
            print("Error: 'books.csv' file not found.")

# --- Main Program ---
library = Library()

while True:
    print("\nLibrary Menu:")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = Book()
        book.book_id = input("Enter book ID: ")
        book.title = input("Enter book title: ")
        book.author = input("Enter author: ")
        library.add_book(book)

    elif choice == "2":
        library.show_books()

    elif choice == "3":
        bid = input("Enter book ID to borrow: ")
        library.borrow_book(bid)

    elif choice == "4":
        bid = input("Enter book ID to return: ")
        library.return_book(bid)

    elif choice == "5":
        title = input("Enter book title to search: ")
        library.search_book(title)

    elif choice == "6":
        break

    else:
        print("Invalid choice, try again.")