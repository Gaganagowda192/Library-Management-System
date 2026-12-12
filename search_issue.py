import book_store


def search_books():
    print("\n--- SEARCH BOOKS ---")

    keyword = input("Enter book title or author name: ").strip()

    if not keyword:
        print("Search keyword cannot be empty!")
        return

    found = False

    for book in book_store.books:
        if (keyword.lower() in book["title"].lower()
                or keyword.lower() in book["author"].lower()):

            print("\nBook Found!")
            print("Book ID:", book["id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Publisher:", book["publisher"])
            print("Status:", book["status"])
            found = True

    if not found:
        print("No matching books found!")


def issue_book():
    print("\n--- ISSUE BOOK ---")

    if not book_store.books:
        print("No books available in the library.")
        return

    try:
        book_id = int(input("Enter Book ID to issue: "))
    except ValueError:
        print("Please enter a valid Book ID!")
        return

    for book in book_store.books:
        if book["id"] == book_id:

            if book["status"] == "Issued":
                print("This book is already issued!")
                return

            book["status"] = "Issued"

            print("\nBook issued successfully!")
            print("Book ID:", book["id"])
            print("Title:", book["title"])
            print("Status: Issued")
            return

    print("Book ID not found!")