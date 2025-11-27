# ===== REPORT MENU =====

from ...utils.validators import pause


def report_menu(report_service):
    """Guide the user through viewing inventory and author summaries."""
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
            pause()
        elif choice == "2":
            books = report_service.books_by_category()

            print("\n=== Books by Category ===\n")

            for category, items in books.items():
                print(f"--- {category} ---")
                if not items:
                    print("  (No books in this category)\n")
                    continue

                for book in items:
                    title = book.get("title", "Unknown")
                    author = book.get("author", "Unknown")
                    year = book.get("year", "Unknown")

                    extra = ""
                    if "size" in book:
                        extra = f" | Size: {book['size']}"
                    if "duration" in book:
                        extra = f" | Duration: {book['duration']}"
                    if "pages" in book:
                        extra = f" | Pages: {book['pages']}" + extra

                    print(f"  - {title} ({year}) by {author}{extra}")
                print()  # blank line after each category
            pause()
        elif choice == "3":
            authors = report_service.authors_summary()
            print("\n=== Books by Author ===")
            for author, count in authors.items():
                print(f"{author}: {count} book(s)")
            pause()
        elif choice == "9":
            break
        else:
            print("Invalid.")