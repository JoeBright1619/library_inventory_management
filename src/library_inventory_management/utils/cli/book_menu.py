from src.library_inventory_management.utils.validators import pause
def manage_books_menu(inventory_service):
    while True:
        print("\n=== Manage Books ===")
        print("1. Add Book")
        print("2. Add EBook")
        print("3. Add AudioBook")
        print("4. View All Books")
        print("5. Search Books by Title")
        print("6. Delete Book")
        print("9. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book_menu(inventory_service)
        elif choice == "2":
            add_ebook_menu(inventory_service)
        elif choice == "3":
            add_audiobook_menu(inventory_service)
        elif choice == "4":
            for book in inventory_service.get_all_books():
                print(book)
            pause()
        elif choice == "5":
            title = input("Enter title keyword: ")
            results = inventory_service.search_by_title(title)
            print("\n--- RESULTS ---")
            for item in results:
                print(item)
            pause()
        elif choice == "6":
            book_id = input("Enter book ID to delete: ")
            if inventory_service.delete_book(book_id):
                print("Deleted successfully.")
            else:
                print("Book not found.")
            pause()
        elif choice == "9":
            break
        else:
            print("Invalid option.")
            pause()
            
            
# ===== BOOK CREATION MENUS =====

def add_book_menu(inventory_service):
    print("\n=== Add Book ===")
    title = input("Title: ")
    author = input("Author name: ")
    year = input("Year: ")
    pages = int(input("Pages: "))
    inventory_service.add_book(title, year, author, pages)
    print(f"Book {title} added.")
    pause()
    


def add_ebook_menu(inventory_service):
    print("\n=== Add EBook ===")
    title = input("Title: ")
    author = input("Author: ")
    file_size = input("File size (MB): ")
    inventory_service.add_ebook(title, author, file_size)
    print(f"EBook {title} added.")
    pause()

def add_audiobook_menu(inventory_service):
    print("\n=== Add AudioBook ===")
    title = input("Title: ")
    author = input("Author: ")
    duration = input("Duration (minutes): ")
    inventory_service.add_audiobook(title, author, duration)
    print(f"AudioBook {title} added.")
    pause()