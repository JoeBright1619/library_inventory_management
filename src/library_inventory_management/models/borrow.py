import datetime

class Borrow:
    """Plain representation of a loan transaction."""

    def __init__(self, borrower_name, book_title, date_borrowed=None):
        """Capture who borrowed what and when the transaction occurred."""
        self.borrower_name = borrower_name
        self.book_title = book_title
        self.date_borrowed = date_borrowed or datetime.date.today()

    def __repr__(self):
        return f"Borrow({self.borrower_name} -> {self.book_title})"
