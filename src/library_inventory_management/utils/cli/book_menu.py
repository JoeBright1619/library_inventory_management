from ...models.author import Author
from src.library_inventory_management.utils.validators import pause


def manage_books_menu(inventory_service):
    """Hub for all book-related CRUD options."""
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
            results = inventory_service.search_books_by_title(title)
            print("\n--- RESULTS ---")
            for item in results:
                print(item)
            pause()
        elif choice == "6":
            book_title = input("Enter book title to delete: ")
            book_type = input("Enter book type:\n1. Book\n2. Ebook\n3. Audiobook\n")
            inventory_service.delete_book(book_title, book_type)
            pause()
        elif choice == "9":
            break
        else:
            print("Invalid option.")
            pause()
            
            
# ===== BOOK CREATION MENUS =====

def add_book_menu(inventory_service):
    """Prompt for the fields necessary to create a physical book."""
    print("\n=== Add Book ===")
    title = input("Title: ")
    author_name = input("Author name: ")
    year = input("Year: ")
    pages = int(input("Pages: "))

    # Reuse an existing author entry when possible so metadata stays in sync.
    existing_author = next(
        (author for author in inventory_service.author_file.read() if author["name"] == author_name),
        None
        )
    
    if existing_author:
        author = Author(existing_author["name"], existing_author.get("bio", ""))
    else:
        author = inventory_service.add_author(author_name)
    # Create the Book object
    inventory_service.add_book(title, year, author, pages)
    print(f"Book {title} added.")
    pause()
    


def add_ebook_menu(inventory_service):
    """Collect inputs required for registering an ebook."""
    print("\n=== Add EBook ===")
    title = input("Title: ")
    year = input("Year: ")
    author_name = input("Author: ")
    pages = int(input("Pages: "))
    file_size = input("File size (MB): ")
    # Maintain a single source of truth for authors just like the book flow.
    existing_author = next(
        (author for author in inventory_service.author_file.read() if author["name"] == author_name),
        None
        )
    
    if existing_author:
        author = Author(existing_author["name"], existing_author.get("bio", ""))
    else:
        author = inventory_service.add_author(author_name)
    
    inventory_service.add_ebook(title, year, author, pages, file_size)
    print(f"EBook {title} added.")
    pause()

def add_audiobook_menu(inventory_service):
    """Collect inputs required for registering an audiobook."""
    print("\n=== Add AudioBook ===")
    title = input("Title: ")
    year = input("Year: ")
    author_name = input("Author: ")
    pages = int(input("Pages: "))
    duration = input("Duration (minutes): ")
    
    existing_author = next(
        (author for author in inventory_service.author_file.read() if author["name"] == author_name),
        None
        )
    
    if existing_author:
        author = Author(existing_author["name"], existing_author.get("bio", ""))
    else:
        author = inventory_service.add_author(author_name)

    inventory_service.add_audiobook(title, year, author, pages, duration)
    print(f"AudioBook {title} added.")
    pause()