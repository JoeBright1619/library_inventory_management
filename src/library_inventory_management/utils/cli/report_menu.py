# ===== REPORT MENU =====

def report_menu(report_service):
    while True:
        print("\n=== Library Reports ===")
        print("1. Inventory Summary")
        print("2. Books by Category")
        print("3. Authors Summary")
        print("9. Back")

        choice = input("Choice: ")

        if choice == "1":
            summary = report_service.inventory_summary()
            print(summary)

        elif choice == "2":
            items = report_service.books_by_category()
            for item in items:
                print(item)

        elif choice == "3":
            authors = report_service.generate_authors_report()
            for line in authors:
                print(line)

        elif choice == "9":
            break
        else:
            print("Invalid.")