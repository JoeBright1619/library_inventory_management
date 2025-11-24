import json
from pathlib import Path
from ..utils.file_handler import FileHandler
from ..models.book import Book

class InventoryService:
    def __init__(self):
        self.file = FileHandler("books.json")

    def add_book(self, title, year, author, pages):
        book = Book(title, year, author, pages)
        books = self.file.read()
        books.append({
            "title": book.title,
            "year": book.year,
            "author": book.author,
            "pages": book.pages,
        })
        self.file.write(books)

    def search_by_title(self, title):
        books = self.file.read()
        matches = [b for b in books if title.lower() in b["title"].lower()]

        if not matches:
            return [f"Book with title {title} does not exist."]

        return matches
    
    def get_all_books(self):
        return self.file.read()
