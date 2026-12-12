import book_store


def view_books():
    print("\n--- LIBRARY BOOKS ---")

    if not book_store.books:
        print("No books available in the library.")
        return

    print("-" * 70)

    for book in book_store.books:
        print("Book ID:", book["id"])
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Publisher:", book["publisher"])
        print("Status:", book["status"])
        print("-" * 70)