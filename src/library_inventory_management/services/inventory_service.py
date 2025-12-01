import json
from pathlib import Path

from ..utils.validators import pause

from ..models.audiobook import AudioBook

from ..models.author import Author
from ..utils.file_handler import FileHandler
from ..models.book import Book
from ..models.ebook import EBook

class InventoryService:
    """Handles persistence and CRUD operations for all catalog resources."""

    def __init__(self):
        """Prepare file handlers for each resource type."""
        self.book_file = FileHandler(filename="books.json")
        self.ebook_file = FileHandler(filename="ebooks.json")
        self.audio_book_file = FileHandler(filename="audiobooks.json")
        self.author_file = FileHandler(filename="authors.json")

    def add_book(self, title, year, author, pages):
        """Persist a new physical book with its metadata."""
        book = Book(title, year, author, pages)
        books = self.book_file.read()
        books.append({
            "title": book.title,
            "year": book.year,
            "author": book.author.name,
            "pages": book.pages,
        })
        self.book_file.write(books)

    def add_ebook(self, title, year, author, pages, file_size_mb):
        """Persist a new eBook entry along with its file size."""
        ebook = EBook(title, year, author, pages, file_size_mb)
        ebooks = self.ebook_file.read()
        ebooks.append({
            "title": ebook.title,
            "year": ebook.year,
            "author": ebook.author.name,
            "pages": ebook.pages,
            "size": f"{ebook.file_size_mb} Mbs"             
        })
        self.ebook_file.write(ebooks)
    
    def add_audiobook(self, title, year, author, pages, duration_minutes):
        """Persist a new audiobook entry with duration in minutes."""
        audiobook = AudioBook(title, year, author, pages, duration_minutes)
        audiobooks = self.audio_book_file.read()
        audiobooks.append({
            "title": audiobook.title,
            "year": audiobook.year,
            "author": audiobook.author.name,
            "pages": audiobook.pages,
            "duration": f"{audiobook.duration_minutes} Minutes"             
        })
        self.audio_book_file.write(audiobooks)
        
    def search_books_by_title(self, title):
        """Return every book whose title contains the supplied keyword."""
        books = self.get_all_books()
        matches = [b for b in books if title.lower() in b["title"].lower()]
        return matches
    
    def search_books_by_author(self, author):
        """Return books where the author's name matches the keyword."""
        books = self.get_all_books()
        matches = [b for b in books if author.lower() in b["author"].lower()]
        return matches
    
    
    def get_all_books(self):
        """Merge all resource files to provide a single catalog view."""
        all_books = (
        self.book_file.read() +
        self.ebook_file.read() +
        self.audio_book_file.read()
    )
        return all_books
    def get_books_by_type(self, book_type):
        """Fetch books from the requested category."""
        if book_type == "book":
            file = self.book_file
        elif book_type == "ebook":
            file = self.ebook_file
        elif book_type == "audiobook":
            file = self.audio_book_file
        else:
            print("Invalid book type \" {book_type}\".")
            return False
        return file.read()
        
    def delete_book(self, title, book_type):
        """Remove a book entry by title using the provided menu category."""
        if book_type == "1":
            file = self.book_file
        elif book_type == "2":
            file = self.ebook_file
        elif book_type == "3":
            file = self.audio_book_file
        else:
            print("Invalid option. please choose the right number")
            return False

        items = file.read()
        updated = [b for b in items if b["title"] != title]

        if len(updated) == len(items):
            print("Book with title {title} doesn't exist")
            return False

        file.write(updated)
        print(f"Book {title} deleted successfully")
        return True

    def add_author(self, name, bio=""):
        """Create and persist a new author profile."""
        author = Author(name, bio)
        authors = self.author_file.read()
        authors.append({
            "name": author.name,
            "bio": author.bio
        })
        
        self.author_file.write(authors)
        return author
    
    def search_authors_by_name(self, name):
        """Return authors whose name contains the provided keyword."""
        authors = self.author_file.read()
        matches = [author for author in authors if name.lower() in author["name"].lower()]
        
        return matches
    
    def get_all_authors(self):
        """Read every stored author entry."""
        return self.author_file.read()  
    
    
    def delete_author(self, name):
        """Remove an author record if it exists."""
        authors = self.author_file.read()

        # Filter out the one we want to delete
        updated_authors = [author for author in authors if author["name"] != name]

        # If nothing changed, the author wasn't found
        if len(updated_authors) == len(authors):
            return False  # not found

        # Save back to file
        self.author_file.write(updated_authors)
        return True  # successfully deleted