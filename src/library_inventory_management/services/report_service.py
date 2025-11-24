class ReportService:

    def __init__(self, inventory_service, author_service, loan_service):
        self.inventory_service = inventory_service
        self.author_service = author_service
        self.loan_service = loan_service

    # 1. INVENTORY SUMMARY
    def inventory_summary(self):
        books = self.inventory_service.get_all_books()
        borrows = self.loan_service.get_all_borrows()

        total_books = len(books)
        total_borrowed = len(borrows)
        total_available = total_books - total_borrowed

        return {
            "total_books": total_books,
            "borrowed_books": total_borrowed,
            "available_books": total_available
        }

    # 2. BOOKS BY CATEGORY (EBook, AudioBook, Normal Book)
    def books_by_category(self):
        books = self.inventory_service.get_all_books()

        categories = {
            "Book": [],
            "EBook": [],
            "AudioBook": []
        }

        for b in books:
            ctype = b.get("type", "Book")  # fallback if type missing
            categories.setdefault(ctype, [])
            categories[ctype].append(b["title"])

        return categories

    # 3. AUTHOR SUMMARY (how many books each author has)
    def authors_summary(self):
        books = self.inventory_service.get_all_books()

        summary = {}
        for b in books:
            author = b["author"]
            summary[author] = summary.get(author, 0) + 1

        return summary
