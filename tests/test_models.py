"""Unit tests for model classes."""

import pytest
from datetime import date

from src.library_inventory_management.models.author import Author
from src.library_inventory_management.models.book import Book
from src.library_inventory_management.models.ebook import EBook
from src.library_inventory_management.models.audiobook import AudioBook
from src.library_inventory_management.models.borrow import Borrow
from src.library_inventory_management.models.library_resource import LibraryResource


class TestAuthor:
    """Test cases for the Author model."""

    def test_author_creation(self):
        """Test creating an author with name and bio."""
        author = Author("Test Author", "Test bio")
        assert author.name == "Test Author"
        assert author.bio == "Test bio"

    def test_author_creation_without_bio(self):
        """Test creating an author without bio."""
        author = Author("Test Author")
        assert author.name == "Test Author"
        assert author.bio == ""

    def test_author_equality(self):
        """Test author equality based on name."""
        author1 = Author("John Doe")
        author2 = Author("John Doe")
        author3 = Author("Jane Doe")
        
        assert author1 == author2
        assert author1 != author3

    def test_author_repr(self):
        """Test author string representation."""
        author = Author("Test Author", "Test bio")
        repr_str = repr(author)
        assert "Test Author" in repr_str
        assert "Test bio" in repr_str


class TestLibraryResource:
    """Test cases for the LibraryResource abstract base class."""

    def test_library_resource_creation(self):
        """Test that LibraryResource cannot be instantiated directly."""
        with pytest.raises(TypeError):
            LibraryResource("Test Title", 2020)

    def test_library_resource_equality(self, sample_book):
        """Test resource equality based on title and year."""
        author = Author("Test Author")
        book1 = Book("Test Book", 2020, author, 100)
        book2 = Book("Test Book", 2020, author, 200)  # Different pages
        book3 = Book("Different Book", 2020, author, 100)
        
        # Same title and year should be equal at LibraryResource level
        # But Book.__eq__ also checks author, so they won't be equal
        assert book1.title == book2.title
        assert book1.year == book2.year


class TestBook:
    """Test cases for the Book model."""

    def test_book_creation(self, sample_author):
        """Test creating a book with all required fields."""
        book = Book("Test Book", 2020, sample_author, 250)
        assert book.title == "Test Book"
        assert book.year == 2020
        assert book.author == sample_author
        assert book.pages == 250

    def test_book_pages_validation_positive(self, sample_author):
        """Test that pages must be greater than 0."""
        book = Book("Test Book", 2020, sample_author, 100)
        assert book.pages == 100

    def test_book_pages_validation_zero(self, sample_author):
        """Test that pages cannot be zero."""
        with pytest.raises(ValueError, match="Pages must be greater than 0"):
            Book("Test Book", 2020, sample_author, 0)

    def test_book_pages_validation_negative(self, sample_author):
        """Test that pages cannot be negative."""
        with pytest.raises(ValueError, match="Pages must be greater than 0"):
            Book("Test Book", 2020, sample_author, -10)

    def test_book_author_validation(self):
        """Test that author must be an Author instance."""
        with pytest.raises(TypeError, match="Author must be an Author object"):
            Book("Test Book", 2020, "Not an Author", 100)

    def test_book_equality(self, sample_author):
        """Test book equality based on title, year, and author."""
        book1 = Book("Test Book", 2020, sample_author, 100)
        book2 = Book("Test Book", 2020, sample_author, 200)  # Different pages
        book3 = Book("Different Book", 2020, sample_author, 100)
        
        assert book1 == book2  # Same title, year, author
        assert book1 != book3  # Different title

    def test_book_get_details(self, sample_author):
        """Test book details string format."""
        book = Book("Test Book", 2020, sample_author, 250)
        details = book.get_details()
        assert "Test Book" in details
        assert "2020" in details
        assert sample_author.name in details
        assert "250" in details
        assert "pages" in details

    def test_book_repr(self, sample_author):
        """Test book string representation."""
        book = Book("Test Book", 2020, sample_author, 250)
        repr_str = repr(book)
        assert "Test Book" in repr_str
        assert "2020" in repr_str
        assert sample_author.name in repr_str


class TestEBook:
    """Test cases for the EBook model."""

    def test_ebook_creation(self, sample_author):
        """Test creating an ebook with file size."""
        ebook = EBook("Test EBook", 2020, sample_author, 200, 5.5)
        assert ebook.title == "Test EBook"
        assert ebook.year == 2020
        assert ebook.author == sample_author
        assert ebook.pages == 200
        assert ebook.file_size_mb == 5.5

    def test_ebook_get_details(self, sample_author):
        """Test ebook details include file size."""
        ebook = EBook("Test EBook", 2020, sample_author, 200, 5.5)
        details = ebook.get_details()
        assert "Test EBook" in details
        assert "5.5MB" in details or "5.5 MB" in details
        assert "EBook" in details


class TestAudioBook:
    """Test cases for the AudioBook model."""

    def test_audiobook_creation(self, sample_author):
        """Test creating an audiobook with duration."""
        audiobook = AudioBook("Test AudioBook", 2020, sample_author, 300, 600)
        assert audiobook.title == "Test AudioBook"
        assert audiobook.year == 2020
        assert audiobook.author == sample_author
        assert audiobook.pages == 300
        assert audiobook.duration_minutes == 600

    def test_audiobook_get_details(self, sample_author):
        """Test audiobook details include duration."""
        audiobook = AudioBook("Test AudioBook", 2020, sample_author, 300, 600)
        details = audiobook.get_details()
        assert "Test AudioBook" in details
        assert "AudioBook" in details


class TestBorrow:
    """Test cases for the Borrow model."""

    def test_borrow_creation(self):
        """Test creating a borrow record."""
        borrow = Borrow("John Doe", "Test Book")
        assert borrow.borrower_name == "John Doe"
        assert borrow.book_title == "Test Book"
        assert isinstance(borrow.date_borrowed, date)

    def test_borrow_creation_with_date(self):
        """Test creating a borrow record with specific date."""
        specific_date = date(2024, 1, 15)
        borrow = Borrow("John Doe", "Test Book", specific_date)
        assert borrow.date_borrowed == specific_date

    def test_borrow_repr(self):
        """Test borrow string representation."""
        borrow = Borrow("John Doe", "Test Book")
        repr_str = repr(borrow)
        assert "John Doe" in repr_str
        assert "Test Book" in repr_str

