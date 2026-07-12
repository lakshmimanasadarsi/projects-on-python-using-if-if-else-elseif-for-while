books = []

while True:
    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter book name: ")
        books.append(book)
        print("Book added successfully.")

    elif choice == "2":
        if len(books) == 0:
            print("Library is empty.")
        else:
            print("\nAvailable Books:")
            for i in range(len(books)):
                print(i + 1, ".", books[i])

    elif choice == "3":
        search = input("Enter book name to search: ")

        if search in books:
            print(search, "is available.")
        else:
            print("Book not found.")

    elif choice == "4":
        delete = input("Enter book name to delete: ")

        if delete in books:
            books.remove(delete)
            print("Book deleted successfully.")
        else:
            print("Book not found.")

    elif choice == "5":
        print("Thank you for using Library Management System.")
        break

    else:
        print("Invalid Choice.")