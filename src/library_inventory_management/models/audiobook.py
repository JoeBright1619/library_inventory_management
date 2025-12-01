from ..models.author import Author
from .book import Book

class AudioBook(Book):
    """Book specialization that captures listening duration."""

    def __init__(self, title, year, author: Author, pages, duration_minutes):
        """Persist the underlying book info and the narration length."""
        super().__init__(title, year, author, pages, "audiobook")
        self.duration_minutes = duration_minutes

    def get_details(self):
        """Extend the base message with audio-specific metadata."""
        return super().get_details() + f" [AudioBook: {self.duration_minutes} hrs]"
