from library_inventory_management.models.author import Author
from .book import Book

class EBook(Book):
    def __init__(self, title, year, author: Author, pages, file_size_mb):
        super().__init__(title, year, author, pages, "ebook")
        self.file_size_mb = file_size_mb

    def get_details(self):
        return super().get_details() + f" [EBook: {self.file_size_mb}MB]"
