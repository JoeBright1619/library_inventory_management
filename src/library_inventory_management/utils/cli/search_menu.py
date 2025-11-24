# ===== SEARCH MENU =====

def search_menu(inventory_service):
    while True:
        print("\n=== Search / Filter ===")
        print("1. By Title")
        print("2. By Author")
        print("3. By Category (Book/EBook/AudioBook)")
        print("9. Back")

        choice = input("Choice: ")

        if choice == "1":
            title = input("Title keyword: ")
            for item in inventory_service.search_by_title(title):
                print(item)

        elif choice == "2":
            author = input("Author keyword: ")
            for item in inventory_service.search_by_author(author):
                print(item)

        elif choice == "3":
            category = input("Enter category (book/ebook/audiobook): ").lower()
            for item in inventory_service.filter_by_type(category):
                print(item)

        elif choice == "9":
            break
        else:
            print("Invalid.")
