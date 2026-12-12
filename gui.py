import tkinter as tk
from tkinter import ttk, messagebox
import book_store


# ---------------- COLOURS ----------------

BG = "#EAF3FC"
WHITE = "#FFFFFF"
BLUE = "#4A80B5"
DARK = "#173B63"

FONT = "Arial"


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Library Management System")
root.geometry("1200x700")
root.minsize(950, 600)
root.configure(bg=BG)


# ---------------- FONTS ----------------

TITLE_FONT = (FONT, 22, "bold")
HEADING_FONT = (FONT, 15, "bold")
NORMAL_FONT = (FONT, 11)
BUTTON_FONT = (FONT, 11, "bold")


# ---------------- MAIN LAYOUT ----------------

sidebar = tk.Frame(root, bg=BG, width=210)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

main_area = tk.Frame(root, bg=WHITE)
main_area.pack(side="right", fill="both", expand=True)


# ---------------- SIDEBAR ----------------

logo = tk.Label(
    sidebar,
    text="📖",
    font=(FONT, 38),
    bg=BG,
    fg=DARK
)
logo.pack(pady=(25, 5))

app_name = tk.Label(
    sidebar,
    text="Library\nManagement\nSystem",
    font=(FONT, 16, "bold"),
    bg=BG,
    fg=DARK
)
app_name.pack(pady=(0, 30))


# ---------------- HEADER ----------------

header = tk.Frame(main_area, bg=BLUE, height=55)
header.pack(fill="x")
header.pack_propagate(False)

welcome = tk.Label(
    header,
    text="Welcome, User",
    font=HEADING_FONT,
    bg=BLUE,
    fg=WHITE
)
welcome.pack(side="right", padx=25, pady=12)


# ---------------- CONTENT AREA ----------------

content = tk.Frame(main_area, bg=WHITE)
content.pack(fill="both", expand=True, padx=25, pady=15)


# ---------------- COMMON FUNCTIONS ----------------

def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


def create_button(parent, text, command):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=BUTTON_FONT,
        bg=BLUE,
        fg=WHITE,
        activebackground=DARK,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=7
    )


def get_book_by_id(book_id):
    for book in book_store.books:
        if book["id"] == book_id:
            return book
    return None


# ---------------- BOOK TABLE ----------------

def create_table(parent, books=None):

    if books is None:
        books = book_store.books

    table_frame = tk.Frame(parent, bg=WHITE)
    table_frame.pack(fill="both", expand=True, pady=10)

    columns = ("ID", "Title", "Author", "Publisher", "Status")

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=12
    )

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=130, anchor="center")

    table.column("Title", width=190)
    table.column("Author", width=150)
    table.column("Publisher", width=150)

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    table.configure(yscrollcommand=scrollbar.set)

    table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    for book in books:
        table.insert(
            "",
            "end",
            values=(
                book["id"],
                book["title"],
                book["author"],
                book["publisher"],
                book["status"]
            )
        )

    return table


# ---------------- SELECTED BOOK ----------------

def selected_book(table):
    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "Selection Required",
            "Please select a book from the table."
        )
        return None

    values = table.item(selected[0], "values")
    return get_book_by_id(int(values[0]))


# ---------------- DASHBOARD ----------------

def show_dashboard():

    clear_content()

    title = tk.Label(
        content,
        text="Library Management System",
        font=TITLE_FONT,
        bg=WHITE,
        fg=DARK
    )
    title.pack(anchor="w", pady=(0, 15))

    # Dashboard summary

    cards = tk.Frame(content, bg=WHITE)
    cards.pack(fill="x", pady=5)

    total = len(book_store.books)

    available = sum(
        1 for book in book_store.books
        if book["status"] == "Available"
    )

    issued = sum(
        1 for book in book_store.books
        if book["status"] == "Issued"
    )

    summary = [
        ("Total Books", total),
        ("Available Books", available),
        ("Issued Books", issued)
    ]

    for label, number in summary:

        card = tk.Frame(
            cards,
            bg=BG,
            highlightbackground=BLUE,
            highlightthickness=1
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=7,
            ipady=12
        )

        tk.Label(
            card,
            text=label,
            font=HEADING_FONT,
            bg=BG,
            fg=DARK
        ).pack(pady=(10, 3))

        tk.Label(
            card,
            text=str(number),
            font=(FONT, 23, "bold"),
            bg=BG,
            fg=DARK
        ).pack(pady=(0, 10))

    # Book collection heading

    collection = tk.Frame(content, bg=WHITE)
    collection.pack(fill="x", pady=(20, 5))

    tk.Label(
        collection,
        text="Books Collection",
        font=HEADING_FONT,
        bg=WHITE,
        fg=DARK
    ).pack(side="left")

    search_entry = tk.Entry(
        collection,
        font=NORMAL_FONT,
        width=25,
        relief="solid",
        bd=1
    )
    search_entry.pack(side="right", padx=5, ipady=5)

    # Book table

    table = create_table(content)

    def search():

        keyword = search_entry.get().strip().lower()

        filtered = [
            book for book in book_store.books
            if keyword in book["title"].lower()
            or keyword in book["author"].lower()
        ]

        table.delete(*table.get_children())

        for book in filtered:
            table.insert(
                "",
                "end",
                values=(
                    book["id"],
                    book["title"],
                    book["author"],
                    book["publisher"],
                    book["status"]
                )
            )

    create_button(
        collection,
        "Search",
        search
    ).pack(side="right", padx=5)

    # Actions

    actions = tk.Frame(content, bg=WHITE)
    actions.pack(pady=10)

    create_button(
        actions,
        "Issue Book",
        lambda: change_status(table, "Issued")
    ).pack(side="left", padx=5)

    create_button(
        actions,
        "Return Book",
        lambda: change_status(table, "Available")
    ).pack(side="left", padx=5)

    create_button(
        actions,
        "Delete Book",
        lambda: delete_selected(table)
    ).pack(side="left", padx=5)


# ---------------- ADD BOOK ----------------

def show_add_book():

    clear_content()

    tk.Label(
        content,
        text="Add New Book",
        font=TITLE_FONT,
        bg=WHITE,
        fg=DARK
    ).pack(anchor="w", pady=15)

    form = tk.Frame(content, bg=WHITE)
    form.pack(anchor="w", padx=30, pady=15)

    fields = {}

    for label in ["Book Title", "Author Name", "Publisher Name"]:

        tk.Label(
            form,
            text=label,
            font=HEADING_FONT,
            bg=WHITE,
            fg=DARK
        ).pack(anchor="w", pady=(12, 5))

        entry = tk.Entry(
            form,
            font=NORMAL_FONT,
            width=40,
            relief="solid",
            bd=1
        )
        entry.pack(ipady=7)

        fields[label] = entry

    def save_book():

        title = fields["Book Title"].get().strip()
        author = fields["Author Name"].get().strip()
        publisher = fields["Publisher Name"].get().strip()

        if not title or not author or not publisher:
            messagebox.showwarning(
                "Missing Details",
                "Please fill in all the fields."
            )
            return

        book = {
            "id": book_store.next_id,
            "title": title,
            "author": author,
            "publisher": publisher,
            "status": "Available"
        }

        book_store.books.append(book)
        book_store.next_id += 1

        messagebox.showinfo(
            "Success",
            "Book added successfully!"
        )

        show_dashboard()

    create_button(
        content,
        "Add Book",
        save_book
    ).pack(anchor="w", padx=30, pady=15)


# ---------------- VIEW BOOKS ----------------

def show_books():

    clear_content()

    tk.Label(
        content,
        text="View Books",
        font=TITLE_FONT,
        bg=WHITE,
        fg=DARK
    ).pack(anchor="w", pady=15)

    table = create_table(content)

    actions = tk.Frame(content, bg=WHITE)
    actions.pack(pady=10)

    create_button(
        actions,
        "Issue Book",
        lambda: change_status(table, "Issued")
    ).pack(side="left", padx=5)

    create_button(
        actions,
        "Return Book",
        lambda: change_status(table, "Available")
    ).pack(side="left", padx=5)

    create_button(
        actions,
        "Delete Book",
        lambda: delete_selected(table)
    ).pack(side="left", padx=5)


# ---------------- SEARCH BOOKS ----------------

def show_search():

    clear_content()

    tk.Label(
        content,
        text="Search Books",
        font=TITLE_FONT,
        bg=WHITE,
        fg=DARK
    ).pack(anchor="w", pady=15)

    search_entry = tk.Entry(
        content,
        font=NORMAL_FONT,
        width=40,
        relief="solid",
        bd=1
    )
    search_entry.pack(anchor="w", pady=10, ipady=7)

    table = create_table(content, [])

    def search_books():

        keyword = search_entry.get().strip().lower()

        if not keyword:
            messagebox.showwarning(
                "Search",
                "Please enter a title or author name."
            )
            return

        results = [
            book for book in book_store.books
            if keyword in book["title"].lower()
            or keyword in book["author"].lower()
        ]

        table.delete(*table.get_children())

        for book in results:
            table.insert(
                "",
                "end",
                values=(
                    book["id"],
                    book["title"],
                    book["author"],
                    book["publisher"],
                    book["status"]
                )
            )

        if not results:
            messagebox.showinfo(
                "Search Results",
                "No matching books found."
            )

    create_button(
        content,
        "Search",
        search_books
    ).pack(anchor="w", pady=10)


# ---------------- ISSUE AND RETURN ----------------

def change_status(table, new_status):

    book = selected_book(table)

    if book is None:
        return

    if book["status"] == new_status:
        messagebox.showinfo(
            "Information",
            "Book is already marked as " + new_status + "."
        )
        return

    book["status"] = new_status

    messagebox.showinfo(
        "Success",
        "Book " + new_status.lower() + " successfully!"
    )

    show_dashboard()


# ---------------- DELETE BOOK ----------------

def delete_selected(table):

    book = selected_book(table)

    if book is None:
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this book?"
    )

    if confirm:

        book_store.books.remove(book)

        messagebox.showinfo(
            "Success",
            "Book deleted successfully!"
        )

        show_dashboard()


# ---------------- NAVIGATION ----------------

navigation = [
    ("Dashboard", show_dashboard),
    ("Add Book", show_add_book),
    ("View Books", show_books),
    ("Search Books", show_search)
]

for text, command in navigation:

    button = tk.Button(
        sidebar,
        text=text,
        command=command,
        font=BUTTON_FONT,
        bg=BG,
        fg=DARK,
        activebackground=BLUE,
        activeforeground=WHITE,
        relief="flat",
        anchor="w",
        cursor="hand2",
        padx=20,
        pady=12
    )

    button.pack(fill="x", padx=12, pady=3)


# Issue, Return and Delete navigation

tk.Frame(
    sidebar,
    bg=BLUE,
    height=1
).pack(fill="x", padx=15, pady=15)


create_button(
    sidebar,
    "Issue Book",
    show_books
).pack(fill="x", padx=12, pady=5)

create_button(
    sidebar,
    "Return Book",
    show_books
).pack(fill="x", padx=12, pady=5)

create_button(
    sidebar,
    "Delete Book",
    show_books
).pack(fill="x", padx=12, pady=5)


# Exit button

tk.Button(
    sidebar,
    text="Exit",
    command=root.destroy,
    font=BUTTON_FONT,
    bg=BG,
    fg=DARK,
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=12
).pack(side="bottom", fill="x", padx=12, pady=20)


# ---------------- TABLE STYLE ----------------

style = ttk.Style()

style.theme_use("default")

style.configure(
    "Treeview",
    background=WHITE,
    foreground=DARK,
    rowheight=35,
    fieldbackground=WHITE,
    font=NORMAL_FONT
)

style.configure(
    "Treeview.Heading",
    background=BG,
    foreground=DARK,
    font=BUTTON_FONT
)

style.map(
    "Treeview",
    background=[("selected", BLUE)],
    foreground=[("selected", WHITE)]
)


# ---------------- START APPLICATION ----------------

show_dashboard()

root.mainloop()