class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title and book.available:
                book.available = False
                return f"{title} kitobi olindi"
        return "Kitob mavjud emas"

    def return_book(self, title):
        for book in self.books:
            if book.title == title and not book.available:
                book.available = True
                return f"{title} kitobi qaytarildi"
        return "Xato!"

    def show_books(self):
        for book in self.books:
            status = "Bor" if book.available else "Band"
            print(book.title, "-", status)


library = Library()
library.add_book(Book("Python", "Guido"))
library.add_book(Book("Clean Code", "Robert Martin"))

library.show_books()
print(library.borrow_book("Python"))
library.show_books()
