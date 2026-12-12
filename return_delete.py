import book_store


def return_book():
    print("\n--- RETURN BOOK ---")

    if not book_store.books:
        print("No books available in the library.")
        return

    try:
        book_id = int(input("Enter Book ID to return: "))
    except ValueError:
        print("Please enter a valid Book ID!")
        return

    for book in book_store.books:
        if book["id"] == book_id:

            if book["status"] == "Available":
                print("This book has not been issued!")
                return

            book["status"] = "Available"

            print("\nBook returned successfully!")
            print("Book ID:", book["id"])
            print("Title:", book["title"])
            print("Status: Available")
            return

    print("Book ID not found!")


def delete_book():
    print("\n--- DELETE BOOK ---")

    if not book_store.books:
        print("No books available in the library.")
        return

    try:
        book_id = int(input("Enter Book ID to delete: "))
    except ValueError:
        print("Please enter a valid Book ID!")
        return

    for book in book_store.books:
        if book["id"] == book_id:

            book_store.books.remove(book)

            print("\nBook deleted successfully!")
            print("Deleted Book ID:", book_id)
            print("Deleted Book Title:", book["title"])
            return

    print("Book ID not found!")