
from src.book import Book
from src.booklist import BookList
from src.user import User
from src.userlist import UserList
from src.loans import Loans

def main():
    # Create collections
    book_list = BookList()
    user_list = UserList()

    # Sample books
    book1 = Book("Python Basics", "John Doe", 2024, "TechPress", 3, "2023-10-01")
    book2 = Book("Linux Guide", "Jane Smith", 2022, "OpenBooks", 2, "2022-06-15")

    book_list.add_book(book1)
    book_list.add_book(book2)

    # Sample users
    user1 = User("user01", "Alice", "Smith", "1", "Main St", "AB1",
                 "alice@example.com", "1999-01-01")
    user2 = User("user02", "Bob", "Brown", "2", "High St", "CD2",
                 "bob@example.com", "1998-02-02")

    user_list.add_user(user1)
    user_list.add_user(user2)

    # Loan system
    loans = Loans(book_list, user_list)

    print("Library system initialized successfully.")

if __name__ == "__main__":
    main()