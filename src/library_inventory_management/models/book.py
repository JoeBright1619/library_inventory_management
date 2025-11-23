from .library_resource import LibraryResource

class Book(LibraryResource):
    def __init__(self, title, year, author, pages):
        super().__init__(title, year)
        self.author = author
        self.pages = pages

    def get_details(self):
        return f"{self.title} ({self.year}) - {self.author}, {self.pages} pages"
