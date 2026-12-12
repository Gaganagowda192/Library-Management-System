from add import add_book
from view import view_books
from search_issue import search_books, issue_book
from return_delete import return_book, delete_book


def main():

    while True:

        print("\n================================")
        print("     LIBRARY MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Book")
        print("2. View Books")
        print("3. Search Books")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_books()

        elif choice == "4":
            issue_book()

        elif choice == "5":
            return_book()

        elif choice == "6":
            delete_book()

        elif choice == "7":
            print("\nThank you for using Library Management System!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()