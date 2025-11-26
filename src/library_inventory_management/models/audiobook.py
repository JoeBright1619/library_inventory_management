from ..models.author import Author
from .book import Book

class AudioBook(Book):
    def __init__(self, title, year, author: Author, pages, duration_minutes):
        super().__init__(title, year, author, pages, "audiobook")
        self.duration_minutes = duration_minutes

    def get_details(self):
        return super().get_details() + f" [AudioBook: {self.duration_hours} hrs]"
