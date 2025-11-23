from ...models.book import Book
from ...models.ebook import EBook
from ...models.audiobook import AudioBook
from ...services.inventory_service import InventoryService
from ...utils.input_handler import safe_input
from ...utils.validators import validate_string
from ...utils.validators import pause

def add_book_menu(inventory_service: InventoryService):
    print("\n--- Add Book ---")
    title = safe_input("Enter title: ")
    validate_string(title, "Title")
    year = int(safe_input("Enter publication year: "))
    author = safe_input("Enter author name: ")
    validate_string(author, "Author")
    pages = int(safe_input("Enter number of pages: "))

    book = Book(title, year, author, pages)
    inventory_service.add_book(book)
    print(f"Book '{title}' added successfully!")
    
    pause()

def add_ebook_menu(inventory_service: InventoryService):
    print("\n--- Add EBook ---")
    title = safe_input("Enter title: ")
    year = int(safe_input("Enter publication year: "))
    author = safe_input("Enter author name: ")
    pages = int(safe_input("Enter number of pages: "))
    size = float(safe_input("Enter file size (MB): "))

    ebook = EBook(title, year, author, pages, size)
    inventory_service.add_book(ebook)
    print(f"EBook '{title}' added successfully!")
    pause()
    
def add_audiobook_menu(inventory_service: InventoryService):
    print("\n--- Add AudioBook ---")
    title = safe_input("Enter title: ")
    year = int(safe_input("Enter publication year: "))
    author = safe_input("Enter author name: ")
    pages = int(safe_input("Enter number of pages: "))
    duration = float(safe_input("Enter duration (hours): "))

    audiobook = AudioBook(title, year, author, pages, duration)
    inventory_service.add_book(audiobook)
    print(f"AudioBook '{title}' added successfully!")
    pause()