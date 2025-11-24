# ===== LOAN MENU =====

def loan_menu(loan_service):
    while True:
        print("\n=== Loan / Return Books ===")
        print("1. Loan Book")
        print("2. Return Book")
        print("3. View Loaned Books")
        print("9. Back")

        choice = input("Choice: ")

        if choice == "1":
            book_id = input("Book ID: ")
            borrower_id = input("Borrower ID: ")
            msg = loan_service.loan_book(book_id, borrower_id)
            print(msg)

        elif choice == "2":
            book_id = input("Book ID to return: ")
            msg = loan_service.return_book(book_id)
            print(msg)

        elif choice == "3":
            loans = loan_service.get_loaned_items()
            print("\n--- LOANED BOOKS ---")
            for item in loans:
                print(item)

        elif choice == "9":
            break
        else:
            print("Invalid.")