import json
from book import Book

class Library:
    def __init__(self):
        self.books = []
        self.load_books()

    def load_books(self):
        try:
            with open("books.json", "r") as file:
                data = json.load(file)
                for item in data:
                    book = Book(
                        item["book_id"],
                        item["title"],
                        item["author"]
                    )
                    self.books.append(book)
        except FileNotFoundError:
            self.books = []

    def save_books(self):
        data = [book.to_dict() for book in self.books]
        with open("books.json", "w") as file:
            json.dump(data, file, indent=4)

    def add_book(self):
        try:
            book_id = input("Enter Book ID: ")
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")

            book = Book(book_id, title, author)
            self.books.append(book)
            self.save_books()

            print("\nBook Added Successfully!\n")

        except Exception as e:
            print("Error:", e)

    def view_books(self):
        if len(self.books) == 0:
            print("\nNo books found.\n")
            return

        print("\n----- Book List -----")
        for book in self.books:
            print(
                f"ID: {book.get_book_id()} | "
                f"Title: {book.get_title()} | "
                f"Author: {book.get_author()}"
            )

    def search_book(self):
        search = input("Enter Book ID: ")

        for book in self.books:
            if book.get_book_id() == search:
                print("\nBook Found!")
                print("ID:", book.get_book_id())
                print("Title:", book.get_title())
                print("Author:", book.get_author())
                return

        print("Book Not Found.")

    def delete_book(self):
        delete_id = input("Enter Book ID to Delete: ")

        for book in self.books:
            if book.get_book_id() == delete_id:
                self.books.remove(book)
                self.save_books()
                print("Book Deleted Successfully.")
                return

        print("Book Not Found.")