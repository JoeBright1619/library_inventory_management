import json
from pathlib import Path

from ..models.author import Author
from ..utils.file_handler import FileHandler
from ..models.book import Book

class InventoryService:
    def __init__(self):
        self.book_file = FileHandler("books.json")
        self.author_file = FileHandler("authors.json")

    def add_book(self, title, year, author, pages):
        
        book = Book(title, year, author, pages)
        books = self.book_file.read()
        books.append({
            "title": book.title,
            "year": book.year,
            "author": book.author,
            "pages": book.pages,
        })
        self.book_file.write(books)

    def search_books_by_title(self, title):
        books = self.book_file.read()
        matches = [b for b in books if title.lower() in b["title"].lower()]

        if not matches:
            return [f"Book with title {title} does not exist."]

        return matches
    
    def get_all_books(self):
        return self.book_file.read()
    
    def add_author(self, name, bio):
        author = Author(name, bio)
        authors = self.author_file.read()
        authors.append({
            "name": author.name,
            "bio": author.bio
        })
        
        self.author_file.write(authors)
    def search_authors_by_name(self, name):
        authors = self.author_file.read()
        matches = [author for author in authors if name.lower() in author["name"].lower()]
        
        return matches
    
    def get_all_authors(self):
        return self.author_file.read()    
    
    
