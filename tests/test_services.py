"""Unit tests for service classes."""

import pytest
from unittest.mock import Mock, patch, MagicMock
from datetime import date

from src.library_inventory_management.services.inventory_service import InventoryService
from src.library_inventory_management.services.loan_service import LoanService
from src.library_inventory_management.services.report_service import ReportService
from src.library_inventory_management.models.author import Author


class TestInventoryService:
    """Test cases for InventoryService."""

    @pytest.fixture
    def inventory_service(self):
        service = InventoryService()

        # separate mocks for each file type
        service.book_file = MagicMock()
        service.ebook_file = MagicMock()
        service.audio_book_file = MagicMock()
        service.author_file = MagicMock()

        # default returns
        service.book_file.read.return_value = []
        service.ebook_file.read.return_value = []
        service.audio_book_file.read.return_value = []
        service.author_file.read.return_value = []

        return service


    def test_add_book(self, inventory_service, sample_author):
        """Test adding a book to inventory."""
        inventory_service.book_file.read.return_value = []
        
        inventory_service.add_book("Test Book", 2020, sample_author, 250)
        
        inventory_service.book_file.write.assert_called_once()
        written_data = inventory_service.book_file.write.call_args[0][0]
        assert len(written_data) == 1
        assert written_data[0]["title"] == "Test Book"
        assert written_data[0]["author"] == sample_author.name
        assert written_data[0]["pages"] == 250

    def test_add_ebook(self, inventory_service, sample_author):
        """Test adding an ebook to inventory."""
        inventory_service.ebook_file.read.return_value = []
        
        inventory_service.add_ebook("Test EBook", 2020, sample_author, 200, 5.5)
        
        inventory_service.ebook_file.write.assert_called_once()
        written_data = inventory_service.ebook_file.write.call_args[0][0]
        assert len(written_data) == 1
        assert written_data[0]["title"] == "Test EBook"
        assert "size" in written_data[0]

    def test_add_audiobook(self, inventory_service, sample_author):
        """Test adding an audiobook to inventory."""
        inventory_service.audio_book_file.read.return_value = []
        
        inventory_service.add_audiobook("Test AudioBook", 2020, sample_author, 300, 600)
        
        inventory_service.audio_book_file.write.assert_called_once()
        written_data = inventory_service.audio_book_file.write.call_args[0][0]
        assert len(written_data) == 1
        assert written_data[0]["title"] == "Test AudioBook"
        assert "duration" in written_data[0]

    def test_search_books_by_title(self, inventory_service, sample_books_data):
        inventory_service.book_file.read.return_value = sample_books_data
        # ebook and audio can stay empty
        results = inventory_service.search_books_by_title("Harry")

        assert len(results) == 1
        assert "Harry Potter" in results[0]["title"]


    def test_search_books_by_author(self, inventory_service, sample_books_data):
        """Test searching books by author."""
        inventory_service.book_file.read.return_value = sample_books_data
        
        results = inventory_service.search_books_by_author("Rowling")
        
        assert len(results) == 1
        assert "Rowling" in results[0]["author"]

    def test_get_all_books(self, inventory_service, sample_books_data, sample_ebooks_data, sample_audiobooks_data):
        """Test getting all books across all types."""
        inventory_service.book_file.read.return_value = sample_books_data
        inventory_service.ebook_file.read.return_value = sample_ebooks_data
        inventory_service.audio_book_file.read.return_value = sample_audiobooks_data
        
        all_books = inventory_service.get_all_books()
        
        assert len(all_books) == 4  # 2 books + 1 ebook + 1 audiobook

    def test_get_books_by_type(self, inventory_service, sample_books_data):
        """Test getting books by specific type."""
        inventory_service.book_file.read.return_value = sample_books_data
        
        books = inventory_service.get_books_by_type("book")
        
        assert len(books) == 2
        assert books == sample_books_data

    def test_get_books_by_type_invalid(self, inventory_service):
        """Test getting books with invalid type."""
        result = inventory_service.get_books_by_type("invalid")
        assert result is False

    def test_delete_book(self, inventory_service, sample_books_data):
        """Test deleting a book."""
        inventory_service.book_file.read.return_value = sample_books_data.copy()
        
        result = inventory_service.delete_book("Harry Potter and the Philosopher's Stone", "1")
        
        assert result is True
        inventory_service.book_file.write.assert_called_once()
        written_data = inventory_service.book_file.write.call_args[0][0]
        assert len(written_data) == 1  # One book removed

    def test_delete_book_not_found(self, inventory_service, sample_books_data):
        """Test deleting a non-existent book."""
        inventory_service.book_file.read.return_value = sample_books_data.copy()
        
        result = inventory_service.delete_book("Non-existent Book", "1")
        
        assert result is False

    def test_add_author(self, inventory_service):
        """Test adding an author."""
        inventory_service.author_file.read.return_value = []
        
        author = inventory_service.add_author("Test Author", "Test bio")
        
        assert isinstance(author, Author)
        assert author.name == "Test Author"
        inventory_service.author_file.write.assert_called_once()

    def test_search_authors_by_name(self, inventory_service, sample_authors_data):
        """Test searching authors by name."""
        inventory_service.author_file.read.return_value = sample_authors_data
        
        results = inventory_service.search_authors_by_name("Rowling")
        
        assert len(results) == 1
        assert "Rowling" in results[0]["name"]

    def test_get_all_authors(self, inventory_service, sample_authors_data):
        """Test getting all authors."""
        inventory_service.author_file.read.return_value = sample_authors_data
        
        authors = inventory_service.get_all_authors()
        
        assert len(authors) == 2

    def test_delete_author(self, inventory_service, sample_authors_data):
        """Test deleting an author."""
        inventory_service.author_file.read.return_value = sample_authors_data.copy()
        
        result = inventory_service.delete_author("J.K. Rowling")
        
        assert result is True
        written_data = inventory_service.author_file.write.call_args[0][0]
        assert len(written_data) == 1  # One author removed

    def test_delete_author_not_found(self, inventory_service, sample_authors_data):
        """Test deleting a non-existent author."""
        inventory_service.author_file.read.return_value = sample_authors_data.copy()
        
        result = inventory_service.delete_author("Non-existent Author")
        
        assert result is False


class TestLoanService:
    """Test cases for LoanService."""

    @pytest.fixture
    def mock_inventory_service(self):
        """Create a mocked InventoryService."""
        mock_service = Mock()
        mock_service.book_file.read.return_value = [
            {"title": "Test Book", "year": 2020, "author": "Test Author", "pages": 250}
        ]
        return mock_service

    @pytest.fixture
    def loan_service(self, mock_inventory_service):
        """Create a LoanService instance with mocked file handler."""
        with patch('src.library_inventory_management.services.loan_service.FileHandler') as mock_file_handler:
            mock_handler = MagicMock()
            mock_handler.read.return_value = []
            mock_file_handler.return_value = mock_handler
            
            service = LoanService(mock_inventory_service)
            service.file = mock_handler
            service.borrows = []
            return service

    def test_borrow_book_success(self, loan_service, mock_inventory_service):
        """Test successfully borrowing a book."""
        result = loan_service.borrow_book("John Doe", "Test Book")
        
        assert "successfully borrowed" in result
        assert len(loan_service.borrows) == 1
        assert loan_service.borrows[0]["borrower_name"] == "John Doe"
        assert loan_service.borrows[0]["book_title"] == "Test Book"

    def test_borrow_book_not_found(self, loan_service, mock_inventory_service):
        """Test borrowing a non-existent book."""
        mock_inventory_service.book_file.read.return_value = []
        
        result = loan_service.borrow_book("John Doe", "Non-existent Book")
        
        assert "does not exist" in result
        assert len(loan_service.borrows) == 0

    def test_borrow_book_already_borrowed(self, loan_service, mock_inventory_service):
        """Test borrowing a book that's already borrowed."""
        loan_service.borrows = [
            {"borrower_name": "Jane Doe", "book_title": "Test Book", "date_borrowed": "2024-01-15"}
        ]
        
        result = loan_service.borrow_book("John Doe", "Test Book")
        
        assert "already borrowed" in result
        assert len(loan_service.borrows) == 1  # Still only one borrow

    def test_search_borrower(self, loan_service):
        """Test searching for a borrower's books."""
        loan_service.borrows = [
            {"borrower_name": "John Doe", "book_title": "Book 1", "date_borrowed": "2024-01-15"},
            {"borrower_name": "John Doe", "book_title": "Book 2", "date_borrowed": "2024-01-16"},
            {"borrower_name": "Jane Doe", "book_title": "Book 3", "date_borrowed": "2024-01-17"}
        ]
        
        results = loan_service.search_borrower("John Doe")
        
        assert len(results) == 2
        assert all(r["borrower_name"] == "John Doe" for r in results)

    def test_return_item_success(self, loan_service):
        """Test successfully returning a book."""
        loan_service.borrows = [
            {"borrower_name": "John Doe", "book_title": "Test Book", "date_borrowed": "2024-01-15"}
        ]
        
        result = loan_service.return_item("John Doe", "Test Book")
        
        assert "successfully returned" in result
        assert len(loan_service.borrows) == 0

    def test_return_item_not_found(self, loan_service):
        """Test returning a book that wasn't borrowed."""
        loan_service.borrows = []
        
        result = loan_service.return_item("John Doe", "Test Book")
        
        assert "No borrow record found" in result

    def test_get_all_borrowers(self, loan_service):
        """Test getting all borrowers."""
        loan_service.borrows = [
            {"borrower_name": "John Doe", "book_title": "Book 1", "date_borrowed": "2024-01-15"},
            {"borrower_name": "Jane Doe", "book_title": "Book 2", "date_borrowed": "2024-01-16"}
        ]
        
        borrowers = loan_service.get_all_borrowers()
        
        assert len(borrowers) == 2

    def test_get_all_borrowed_books(self, loan_service):
        """Test getting all borrowed book titles."""
        loan_service.borrows = [
            {"borrower_name": "John Doe", "book_title": "Book 1", "date_borrowed": "2024-01-15"},
            {"borrower_name": "Jane Doe", "book_title": "Book 2", "date_borrowed": "2024-01-16"}
        ]
        
        borrowed_titles = loan_service.get_all_borrowed_books()
        
        assert len(borrowed_titles) == 2
        assert "Book 1" in borrowed_titles
        assert "Book 2" in borrowed_titles


class TestReportService:
    """Test cases for ReportService."""

    @pytest.fixture
    def mock_inventory_service(self):
        """Create a mocked InventoryService."""
        mock_service = Mock()
        mock_service.book_file.read.return_value = [
            {"title": "Book 1", "author": "Author A", "year": 2020}
        ]
        mock_service.ebook_file.read.return_value = [
            {"title": "EBook 1", "author": "Author B", "year": 2021}
        ]
        mock_service.audio_book_file.read.return_value = [
            {"title": "AudioBook 1", "author": "Author A", "year": 2022}
        ]
        mock_service.get_all_books.return_value = [
            {"title": "Book 1", "author": "Author A", "year": 2020},
            {"title": "EBook 1", "author": "Author B", "year": 2021},
            {"title": "AudioBook 1", "author": "Author A", "year": 2022}
        ]
        return mock_service

    @pytest.fixture
    def mock_loan_service(self):
        """Create a mocked LoanService."""
        mock_service = Mock()
        mock_service.get_all_borrowed_books.return_value = ["Book 1"]
        return mock_service

    @pytest.fixture
    def report_service(self, mock_inventory_service, mock_loan_service):
        """Create a ReportService instance."""
        return ReportService(mock_inventory_service, mock_loan_service)

    def test_inventory_summary(self, report_service, mock_inventory_service, mock_loan_service):
        """Test inventory summary report."""
        summary = report_service.inventory_summary()
        
        assert summary["total_books"] == 3
        assert summary["borrowed_books"] == 1
        assert summary["available_books"] == 2

    def test_books_by_category(self, report_service, mock_inventory_service):
        """Test books by category report."""
        categories = report_service.books_by_category()
        
        assert "Book" in categories
        assert "EBook" in categories
        assert "AudioBook" in categories
        assert len(categories["Book"]) == 1
        assert len(categories["EBook"]) == 1
        assert len(categories["AudioBook"]) == 1

    def test_authors_summary(self, report_service, mock_inventory_service):
        """Test authors summary report."""
        summary = report_service.authors_summary()
        
        assert summary["Author A"] == 2  # Book 1 and AudioBook 1
        assert summary["Author B"] == 1  # EBook 1

