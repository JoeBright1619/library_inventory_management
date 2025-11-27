from .library_resource import LibraryResource
from .author import Author

class Book(LibraryResource):
    """Concrete representation of a physical book."""

    def __init__(self, title, year, author: Author, pages, type = "Book"):
        """Initialize the shared LibraryResource data and book specifics."""
        super().__init__(title, year)
        self.author = author
        self.pages = pages
        self.pages

    # ---------- Properties ----------
    @property
    def pages(self):
        """Expose the validated page count."""
        return self._pages

    @pages.setter
    def pages(self, value):
        """Ensure pages remain a positive integer."""
        if value <= 0:
            raise ValueError("Pages must be greater than 0")
        self._pages = value

    @property
    def author(self):
        """Expose the normalized Author instance."""
        return self._author

    @author.setter
    def author(self, value):
        """Guarantee that the author attribute always stores Author objects."""
        if not isinstance(value, Author):
            raise TypeError("Author must be an Author object")
        self._author = value
        
    @property
    def type(self):
        """Return the resource subtype classification."""
        return self._type

    @type.setter
    def type(self, value):
        """Set the classification while relying on downstream validation logic."""
        if not ("book"|"ebook"|"audiobook"):
            raise TypeError("Invalid book type")
        self._type = value
    
    # ---------- Magic Methods ----------
    def __repr__(self):
        return f"Book(title={self.title!r}, year={self.year}, author={self.author.name!r})"

    def __eq__(self, other):
        """Book equality is determined by title, year, and author."""
        return (
            isinstance(other, Book)
            and self.title == other.title
            and self.year == other.year
            and self.author == other.author
        )

    # ---------- Details ----------
    def get_details(self):
        """Provide a friendly string summary for CLI/menu listings."""
        return f"{self.title} ({self.year}) - {self.author.name}, {self.pages} pages"
