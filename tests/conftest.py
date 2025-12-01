"""Pytest configuration and shared fixtures for all tests."""

import pytest
import tempfile
import json
from pathlib import Path
from unittest.mock import Mock, patch

from src.library_inventory_management.models.author import Author
from src.library_inventory_management.models.book import Book
from src.library_inventory_management.models.ebook import EBook
from src.library_inventory_management.models.audiobook import AudioBook


@pytest.fixture
def sample_author():
    """Create a sample Author instance for testing."""
    return Author("J.K. Rowling", "British author, best known for Harry Potter series")


@pytest.fixture
def sample_book(sample_author):
    """Create a sample Book instance for testing."""
    return Book("Harry Potter and the Philosopher's Stone", 1997, sample_author, 223)


@pytest.fixture
def sample_ebook(sample_author):
    """Create a sample EBook instance for testing."""
    return EBook("The Hobbit", 1937, sample_author, 310, 2.5)


@pytest.fixture
def sample_audiobook(sample_author):
    """Create a sample AudioBook instance for testing."""
    return AudioBook("1984", 1949, sample_author, 328, 600)


@pytest.fixture
def temp_data_dir(tmp_path):
    """Create a temporary data directory for file-based tests."""
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    return data_dir


@pytest.fixture
def sample_books_data():
    """Sample books JSON data."""
    return [
        {
            "title": "Harry Potter and the Philosopher's Stone",
            "year": 1997,
            "author": "J.K. Rowling",
            "pages": 223
        },
        {
            "title": "The Hobbit",
            "year": 1937,
            "author": "J.R.R. Tolkien",
            "pages": 310
        }
    ]


@pytest.fixture
def sample_ebooks_data():
    """Sample ebooks JSON data."""
    return [
        {
            "title": "Digital Book",
            "year": 2020,
            "author": "Tech Author",
            "pages": 150,
            "size": "1.5 Mbs"
        }
    ]


@pytest.fixture
def sample_audiobooks_data():
    """Sample audiobooks JSON data."""
    return [
        {
            "title": "Audio Story",
            "year": 2021,
            "author": "Narrator Author",
            "pages": 200,
            "duration": "480 Minutes"
        }
    ]


@pytest.fixture
def sample_authors_data():
    """Sample authors JSON data."""
    return [
        {
            "name": "J.K. Rowling",
            "bio": "British author, best known for Harry Potter series"
        },
        {
            "name": "J.R.R. Tolkien",
            "bio": "English writer and philologist"
        }
    ]


@pytest.fixture
def sample_borrows_data():
    """Sample borrows JSON data."""
    return [
        {
            "borrower_name": "John Doe",
            "book_title": "Harry Potter and the Philosopher's Stone",
            "date_borrowed": "2024-01-15"
        }
    ]

