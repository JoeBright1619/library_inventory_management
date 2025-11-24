# ===== BORROWERS MENU =====

def manage_borrowers_menu(inventory_service):
    while True:
        print("\n=== Manage Borrowers ===")
        print("1. Add Borrower")
        print("2. View All Borrowers")
        print("3. Search Borrower by Name")
        print("9. Back")

        choice = input("Choice: ")

        if choice == "1":
            name = input("Borrower name: ")
            inventory_service.add_borrower(name)
            print("Borrower added.")
        elif choice == "2":
            for b in inventory_service.get_all_borrowers():
                print(b)
        elif choice == "3":
            kw = input("Search name: ")
            results = inventory_service.search_borrowers(kw)
            for r in results:
                print(r)
        elif choice == "9":
            break
        else:
            print("Invalid.")
