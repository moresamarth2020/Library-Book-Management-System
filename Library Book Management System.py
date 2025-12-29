library = []

def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")

    book = {
        "title": title,
        "author": author,
        "available": True
    }

    library.append(book)
    print("✔ Book added successfully!\n")


def view_books():
    if not library:
        print("No books available.\n")
        return

    print("\n----- LIBRARY BOOKS -----")
    for i, book in enumerate(library, start=1):
        status = "Available" if book["available"] else "Issued"
        print(f"{i}. {book['title']} by {book['author']} - {status}")
    print()


def issue_book():
    view_books()
    choice = int(input("Enter book number to issue: ")) - 1

    if library[choice]["available"]:
        library[choice]["available"] = False
        print("📕 Book issued successfully!\n")
    else:
        print("❌ Book already issued.\n")


def return_book():
    view_books()
    choice = int(input("Enter book number to return: ")) - 1

    library[choice]["available"] = True
    print("📗 Book returned successfully!\n")


def library_system():
    while True:
        print("----- LIBRARY MANAGEMENT MENU -----")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            print("Thank you for using Library System!")
            break
        else:
            print("Invalid choice. Try again.\n")

library_system()
