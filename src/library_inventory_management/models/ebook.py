from ..models.author import Author
from .book import Book

class EBook(Book):
    """Digital-only variant that tracks file size."""

    def __init__(self, title, year, author: Author, pages, file_size_mb):
        """Persist common attributes alongside the download size."""
        super().__init__(title, year, author, pages, "ebook")
        self.file_size_mb = file_size_mb

    def get_details(self):
        """Include file-size context for display."""
        return super().get_details() + f" [EBook: {self.file_size_mb}MB]"
