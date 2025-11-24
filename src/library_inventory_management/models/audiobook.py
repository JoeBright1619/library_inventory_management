from library_inventory_management.models.author import Author
from .book import Book

class AudioBook(Book):
    def __init__(self, title, year, author: Author, pages, duration_hours):
        super().__init__(title, year, author, pages, "audiobook")
        self.duration_hours = duration_hours

    def get_details(self):
        return super().get_details() + f" [AudioBook: {self.duration_hours} hrs]"
