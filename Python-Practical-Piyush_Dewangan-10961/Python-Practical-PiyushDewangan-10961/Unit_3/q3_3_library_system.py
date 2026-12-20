# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 3
# Question : 3.3 - OOP Library Management Capstone
from datetime import datetime


class LibraryError(Exception):
    """Raised for any library rule violation."""


class Book:
    def __init__(self, isbn, title, author):
        if not Book.is_valid_isbn(isbn):
            raise LibraryError("Invalid ISBN (must be 10 or 13 digits).")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def is_valid_isbn(isbn):
        s = isbn.replace("-", "")
        return s.isdigit() and len(s) in (10, 13)

    def __str__(self):
        status = "Available" if self.available else "Issued"
        return f"{self.isbn:<15}{self.title:<28}{self.author:<20}{status}"


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = []          # list of Book objects
        self.fine_balance = 0.0


class Library:
    default_loan_days = 14
    FINE_PER_DAY = 2.0

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise LibraryError("Loan days must be positive.")
        cls.default_loan_days = days

    def _record(self, text):
        self.log.append(f"{datetime.now():%Y-%m-%d %H:%M:%S} | {text}")

    def add_book(self, book):
        if book.isbn in self.catalog:
            raise LibraryError("Book with this ISBN already exists.")
        self.catalog[book.isbn] = book
        self._record(f"ADD BOOK {book.isbn} '{book.title}'")

    def add_member(self, member):
        if member.member_id in self.members:
            raise LibraryError("Member ID already exists.")
        self.members[member.member_id] = member
        self._record(f"ADD MEMBER {member.member_id} {member.name}")

    def search(self, keyword):
        k = keyword.lower()
        return [b for b in self.catalog.values() if k in b.title.lower() or k in b.author.lower()]

    def _get(self, isbn, mid):
        if isbn not in self.catalog:
            raise LibraryError("Book not found.")
        if mid not in self.members:
            raise LibraryError("Member not found.")
        return self.catalog[isbn], self.members[mid]

    def issue(self, isbn, mid):
        book, member = self._get(isbn, mid)
        if not book.available:
            raise LibraryError(f"'{book.title}' is currently unavailable.")
        if len(member.borrowed) >= Member.MAX_BOOKS:
            raise LibraryError(f"Borrowing limit ({Member.MAX_BOOKS}) reached.")
        if member.fine_balance > 0:
            raise LibraryError(f"Clear pending fine of Rs. {member.fine_balance:.2f} first.")
        book.available = False
        member.borrowed.append(book)
        self._record(f"ISSUE {book.isbn} -> {member.name}")

    def return_book(self, isbn, mid, days_kept):
        book, member = self._get(isbn, mid)
        if book not in member.borrowed:
            raise LibraryError("This member has not borrowed that book.")
        late = max(0, days_kept - Library.default_loan_days)
        fine = late * Library.FINE_PER_DAY
        member.borrowed.remove(book)
        member.fine_balance += fine
        book.available = True
        self._record(f"RETURN {book.isbn} <- {member.name}, late days={late}, fine={fine:.2f}")
        return fine

    def pay_fine(self, mid):
        if mid not in self.members:
            raise LibraryError("Member not found.")
        m = self.members[mid]
        paid, m.fine_balance = m.fine_balance, 0.0
        self._record(f"FINE PAID {m.name} Rs. {paid:.2f}")
        return paid


def main():
    lib = Library()
    for isbn, t, a in [("9780131103627", "The C Programming Language", "Kernighan"),
                       ("9780596007973", "Head First Python", "Paul Barry"),
                       ("9781491957660", "Fluent Python", "Luciano Ramalho"),
                       ("9780134685991", "Effective Java", "Joshua Bloch")]:
        lib.add_book(Book(isbn, t, a))
    lib.add_member(Member("M1", "Piyush"))
    lib.add_member(Member("M2", "Anjali"))

    while True:
        print(f"\n===== LIBRARY (loan period: {Library.default_loan_days} days) =====")
        print("1.List books 2.Search 3.Add book 4.Add member 5.Issue 6.Return")
        print("7.Pay fine 8.Set loan days 9.Show log 0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "0":
                break
            elif ch == "1":
                for b in lib.catalog.values():
                    print(" ", b)
            elif ch == "2":
                res = lib.search(input("Title/author keyword: "))
                print(*(f"  {b}" for b in res), sep="\n") if res else print("  No match.")
            elif ch == "3":
                lib.add_book(Book(input("ISBN: ").strip(), input("Title: "), input("Author: ")))
            elif ch == "4":
                lib.add_member(Member(input("Member ID: ").strip(), input("Name: ")))
            elif ch == "5":
                lib.issue(input("ISBN: ").strip(), input("Member ID: ").strip())
                print("  Book issued.")
            elif ch == "6":
                fine = lib.return_book(input("ISBN: ").strip(), input("Member ID: ").strip(),
                                       int(input("Days kept: ")))
                print(f"  Returned. Fine: Rs. {fine:.2f}")
            elif ch == "7":
                print(f"  Paid Rs. {lib.pay_fine(input('Member ID: ').strip()):.2f}")
            elif ch == "8":
                Library.set_loan_days(int(input("New loan days: ")))
            elif ch == "9":
                print(*lib.log, sep="\n")
            else:
                print("  Invalid choice.")
        except LibraryError as e:
            print("  Error:", e)
        except ValueError:
            print("  Error: please enter a valid number.")


if __name__ == "__main__":
    main()
