# ===== LOAN MENU =====

from ...utils.validators import pause


def loan_menu(loan_service):
    """Allow staff to loan out, return, and inspect borrowed titles."""
    while True:
        print("\n=== Loan / Return Books ===")
        print("1. Loan Book")
        print("2. Return Book")
        print("3. View Loaned Books")
        print("9. Back")

        choice = input("Choice: ")

        if choice == "1":
            name = input("Borrower name: ")
            title = input("Book title to borrow: ")
            print(loan_service.borrow_book(name, title))
            pause()

        elif choice == "2":
            borrower_name = input("Enter the borrower's name: ")
            book_title = input("Enter the book title: ")
            print(loan_service.return_item(borrower_name, book_title))
            pause()

        elif choice == "3":
            loans = loan_service.get_all_borrowed_books()
            print("\n--- LOANED BOOKS ---")
            for item in loans:
                print(item)
            pause()
        elif choice == "9":
            break
        else:
            print("Invalid.")