# ===== BORROWERS MENU =====

from ...utils.validators import pause


def manage_borrowers_menu(loan_service):
    """Entry point for browsing and filtering borrower data."""
    while True:
        print("\n=== Manage Borrowers ===")
        print("1. View All Borrowers")
        print("2. Search Borrowed books by Borrower Name")
        print("9. Back")

        choice = input("Choice: ")

        if choice == "1":
            for b in loan_service.get_all_borrowers():
                print(b)
            pause()
            
        elif choice == "2":
            kw = input("Search name: ")
            results = loan_service.search_borrower(kw)
            if not results:
                print(f"There is no borrower with name {kw}")
            else:
                print(f"Books that {kw} borrowed:")
                for r in results:
                    print(r["book_title"], "-", r["date_borrowed"])
            pause()
            
        elif choice == "9":
            break
        else:
            print("Invalid.")
