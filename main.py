from src.library_inventory_management.utils.cli.menus import add_book_menu, add_ebook_menu, add_audiobook_menu
from src.library_inventory_management.services.inventory_service import InventoryService

inventory_service = InventoryService()

def main_menu():
    while True:
        print("\n=== Library Inventory System ===")
        print("1. Add Book")
        print("2. Add EBook")
        print("3. Add AudioBook")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book_menu(inventory_service)
        elif choice == "2":
            add_ebook_menu(inventory_service)
        elif choice == "3":
            add_audiobook_menu(inventory_service)
        elif choice == "9":
            print("Exiting...")
            break
        else:
            print("Option not implemented yet.")
            
            
            

if __name__ == "__main__":
    main_menu()

