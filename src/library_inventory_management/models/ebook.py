from .book import Book

class EBook(Book):
    def __init__(self, title, year, author, pages, file_size_mb):
        super().__init__(title, year, author, pages)
        self.file_size_mb = file_size_mb

    def get_details(self):
        return super().get_details() + f" [EBook: {self.file_size_mb}MB]"
