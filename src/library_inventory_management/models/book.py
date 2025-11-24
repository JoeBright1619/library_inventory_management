from .library_resource import LibraryResource
from .author import Author

class Book(LibraryResource):
    def __init__(self, title, year, author: Author, pages):
        super().__init__(title, year)
        self.author = author
        self.pages = pages

    # ---------- Properties ----------
    @property
    def pages(self):
        return self._pages

    @pages.setter
    def pages(self, value):
        if value <= 0:
            raise ValueError("Pages must be greater than 0")
        self._pages = value

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise TypeError("Author must be an Author object")
        self._author = value

    # ---------- Magic Methods ----------
    def __repr__(self):
        return f"Book(title={self.title!r}, year={self.year}, author={self.author.name!r})"

    def __eq__(self, other):
        return (
            isinstance(other, Book)
            and self.title == other.title
            and self.year == other.year
            and self.author == other.author
        )

    # ---------- Details ----------
    def get_details(self):
        return f"{self.title} ({self.year}) - {self.author.name}, {self.pages} pages"
