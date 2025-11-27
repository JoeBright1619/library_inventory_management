"""Entrypoint for the interactive library inventory CLI application."""

from src.library_inventory_management.services.report_service import ReportService
from src.library_inventory_management.utils.cli.authors_menu import manage_authors_menu
from src.library_inventory_management.utils.cli.book_menu import manage_books_menu
from src.library_inventory_management.utils.cli.borrowers_menu import manage_borrowers_menu
from src.library_inventory_management.utils.cli.loan_menu import loan_menu
from src.library_inventory_management.utils.cli.report_menu import report_menu
from src.library_inventory_management.utils.cli.search_menu import search_menu
from src.library_inventory_management.services.inventory_service import InventoryService
from src.library_inventory_management.services.loan_service import LoanService

inventory_service = InventoryService()
loan_service = LoanService(inventory_service)

report_service = ReportService(inventory_service, loan_service)

def main_menu():
    """Display the main navigation menu and route user selections."""
    while True:
        print("\n=== Library Inventory System ===")
        print("1. Manage Books")
        print("2. Manage Authors")
        print("3. Manage Borrowers")
        print("4. Search / Filter Library")
        print("5. Loan / Return Books")
        print("6. Generate Reports")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manage_books_menu(inventory_service)
        elif choice == "2":
            manage_authors_menu(inventory_service)
        elif choice == "3":
            manage_borrowers_menu(loan_service)
        elif choice == "4":
            search_menu(inventory_service)
        elif choice == "5":
            loan_menu(loan_service)
        elif choice == "6":
            report_menu(report_service)
        elif choice == "9":
            print("Exiting...")
            break
        else:
            print("Invalid option.")
            
            
            

if __name__ == "__main__":
    main_menu()

