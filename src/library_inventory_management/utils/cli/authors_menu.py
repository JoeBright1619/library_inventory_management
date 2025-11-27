# ===== AUTHORS MENU =====

from ...utils.validators import pause


def manage_authors_menu(inventory_service):
    """CLI loop for creating, listing, and searching author records."""
    while True:
        print("\n=== Manage Authors ===")
        print("1. Add Author")
        print("2. View All Authors")
        print("3. Search Authors by Name")
        print("9. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Author name: ")
            bio = input("Bio: ")
            inventory_service.add_author(name, bio)
            print("Author added.")
            pause()
        elif choice == "2":
            for a in inventory_service.get_all_authors():
                print(a)
            pause()
        elif choice == "3":
            keyword = input("Search name: ")
            authors = inventory_service.search_authors_by_name(keyword)
            for a in authors:
                print(a)
            pause()
        elif choice == "9":
            break
        else:
            print("Invalid option.")
            pause()