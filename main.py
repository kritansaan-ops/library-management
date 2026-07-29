from library import Library

library = Library()

while True:
    print("\n========== Library Management System ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        library.search_book()

    elif choice == "4":
        library.delete_book()

    elif choice == "5":
        print("Thank you for using Library Management System.")
        break

    else:
        print("Invalid Choice! Please try again.")