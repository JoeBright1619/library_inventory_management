class ReportService:
    """Aggregate information across inventory and loan data."""

    def __init__(self, inventory_service, loan_service):
        """Store the collaborating services required for cross-cutting views."""
        self.inventory_service = inventory_service
        self.loan_service = loan_service

    # 1. INVENTORY SUMMARY
    def inventory_summary(self):
        """Return a quick snapshot of total, borrowed, and available counts."""
        books = self.inventory_service.get_all_books()
        borrows = self.loan_service.get_all_borrowed_books()

        total_books = len(books)
        total_borrowed = len(borrows)
        total_available = total_books - total_borrowed

        return {
            "total_books": total_books,
            "borrowed_books": total_borrowed,
            "available_books": total_available
        }

    # 2. BOOKS BY CATEGORY (EBook, AudioBook, Normal Book)
    def books_by_category(self):
        """Group the stored books by their underlying storage file."""

        categories = {
            "Book": self.inventory_service.book_file.read(),
            "EBook": self.inventory_service.ebook_file.read(),
            "AudioBook": self.inventory_service.audio_book_file.read()
        }

        return categories

    # 3. AUTHOR SUMMARY (how many books each author has)
    def authors_summary(self):
        """Count how many titles each author currently has in the catalog."""
        books = self.inventory_service.get_all_books()

        summary = {}
        for b in books:
            author = b["author"]
            summary[author] = summary.get(author, 0) + 1

        return summary
