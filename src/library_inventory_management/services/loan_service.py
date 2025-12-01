import datetime
from src.library_inventory_management.utils.file_handler import FileHandler

class LoanService:
    """Manage borrowing records backed by the JSON store."""

    def __init__(self, inventory_service):
        """Keep a reference to inventory for validation and load existing loans."""
        self.inventory_service = inventory_service
        self.file = FileHandler(filename="borrows.json")
        self.borrows = self.load_borrows()

    def load_borrows(self):
        """Load borrow entries from disk."""
        data = self.file.read()
        return data  # list of dicts

    def save_borrows(self):
        """Persist the in-memory borrow list."""
        self.file.write(self.borrows)

    def borrow_book(self, borrower_name, book_title):
        """Record a loan once availability checks pass."""
        # Find the book in inventory
        book = next((book for book in self.inventory_service.book_file.read() 
             if book["title"].lower() == book_title.lower()), None)
        if not book:
            return f"Book '{book_title}' does not exist."
        
        # Check if book is already borrowed
        if any(borrowed["book_title"].lower() == book_title.lower() for borrowed in self.borrows):
            return f"Book '{book_title}' is already borrowed."

        # Add borrow record
        borrow_entry = {
            "borrower_name": borrower_name,
            "book_title": book_title,
            "date_borrowed": datetime.date.today().isoformat()
        }
        self.borrows.append(borrow_entry)
        self.save_borrows()

        return f"{borrower_name} successfully borrowed '{book_title}'."
    
    def search_borrower(self, borrower_name):
        """Return all borrow entries that belong to the provided user."""
        return [b for b in self.borrows if b["borrower_name"].lower() == borrower_name.lower()]


    def return_item(self, borrower_name, book_title):
        """Remove an existing borrow entry if the book is returned."""
        # Find the borrow record
        record = next((b for b in self.borrows if b["borrower_name"] == borrower_name and b["book_title"].lower() == book_title.lower()), None)
        if not record:
            return f"No borrow record found for '{book_title}' by {borrower_name}."

        self.borrows.remove(record)
        self.save_borrows()
        return f"{borrower_name} successfully returned '{book_title}'."
    
    def get_all_borrowers(self):
        """Expose the raw borrow list for menu displays."""
        return self.borrows
    
    def get_all_borrowed_books(self):
        """Return just the titles that are currently on loan."""
        return [b["book_title"] for b in self.borrows]