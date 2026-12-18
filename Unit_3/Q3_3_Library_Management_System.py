# Name: Sourav Kumar | Roll No: RU-25-11453 | Unit: 3 | Question: 3.3
# OOP Library Management Capstone

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = []
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.books, self.members, self.logs = {}, {}, []

    @classmethod
    def set_loan_days(cls, days):
        if days > 0:
            cls.default_loan_days = days

    def add_book(self, book):
        if not Book.valid_isbn(book.isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, text):
        text = text.lower()
        return [b for b in self.books.values() if text in b.title.lower() or text in b.author.lower()]

    def issue(self, isbn, member_id):
        book, member = self.books[isbn], self.members[member_id]
        if not book.available:
            raise ValueError("Book is currently unavailable.")
        if len(member.borrowed) >= 3:
            raise ValueError("Borrowing limit reached.")
        due = date.today() + timedelta(days=self.default_loan_days)
        book.available = False
        member.borrowed.append((isbn, due))
        self.logs.append(f"{date.today()}: {member.name} borrowed {book.title}")
        return due

    def return_book(self, isbn, member_id):
        member = self.members[member_id]
        for item in member.borrowed:
            if item[0] == isbn:
                due = item[1]
                overdue = max(0, (date.today() - due).days)
                fine = overdue * 5
                member.fine_balance += fine
                member.borrowed.remove(item)
                self.books[isbn].available = True
                self.logs.append(f"{date.today()}: {member.name} returned {self.books[isbn].title}; fine Rs.{fine}")
                return fine
        raise ValueError("This member has not borrowed that book.")

def main():
    library = Library()
    library.add_book(Book("1234567890", "Python Basics", "A. Author"))
    library.add_book(Book("1234567890123", "Data Structures", "B. Writer"))
    library.add_member(Member("M01", "Sourav"))
    while True:
        print("\\n1.Search 2.Issue 3.Return 4.Show books 5.Show logs 0.Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0": break
            elif choice == "1":
                for book in library.search(input("Title/author keyword: ")):
                    print(book.isbn, book.title, "-", "Available" if book.available else "Issued")
            elif choice == "2":
                due = library.issue(input("ISBN: ").strip(), input("Member ID: ").strip())
                print("Issued successfully. Due date:", due)
            elif choice == "3":
                fine = library.return_book(input("ISBN: ").strip(), input("Member ID: ").strip())
                print("Book returned. Fine: Rs.", fine)
            elif choice == "4":
                for book in library.books.values():
                    print(book.isbn, book.title, book.author, book.available)
            elif choice == "5":
                print("\\n".join(library.logs) or "No transactions yet.")
            else:
                print("Invalid choice.")
        except (KeyError, ValueError) as error:
            print("Error:", error)

if __name__ == "__main__":
    main()
