class LoanService:
    def borrow_item(self, borrower, book_title):
        borrower.borrowed_items.append(book_title)

    def return_item(self, borrower, book_title):
        if book_title in borrower.borrowed_items:
            borrower.borrowed_items.remove(book_title)
