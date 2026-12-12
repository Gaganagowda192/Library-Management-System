import book_store


def add_book():
    print("\n--- ADD NEW BOOK ---")

    title = input("Enter book title: ")
    author = input("Enter author name: ")
    publisher = input("Enter publisher name: ")

    if not title.strip():
        print("Book title cannot be empty!")
        return

    if not author.strip():
        print("Author name cannot be empty!")
        return

    if not publisher.strip():
        print("Publisher name cannot be empty!")
        return

    book = {
        "id": book_store.next_id,
        "title": title.strip(),
        "author": author.strip(),
        "publisher": publisher.strip(),
        "status": "Available"
    }

    book_store.books.append(book)

    print("\nBook added successfully!")
    print("Book ID:", book_store.next_id)
    print("Title:", title.strip())
    print("Author:", author.strip())
    print("Publisher:", publisher.strip())
    print("Status: Available")

    book_store.next_id += 1