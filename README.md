# Library Inventory Management

A lightweight, menu-driven CLI for tracking physical books, ebooks, and audiobooks, managing borrowers, and generating quick summaries—all persisted in simple JSON files.

## Features

- **Unified catalog**: add, list, search, and delete items across formats with shared author metadata.
- **Borrowing workflow**: record checkouts, prevent duplicate loans, and accept returns.
- **Reporting**: overview total items, availability, and author contributions.
- **File-based storage**: portable JSON datasets under `data/`.

## Project Structure

```
.
├── data/                       # books.json, ebooks.json, audiobooks.json, authors.json, borrows.json
├── main.py                     # CLI entry point and main menu loop
├── src/library_inventory_management/
│   ├── models/                 # Book, AudioBook, EBook, Author, Borrow, LibraryResource
│   ├── services/               # Inventory, loan, and report coordination
│   └── utils/
│       ├── cli/                # Menu flows for books, authors, borrowers, loans, reports, search
│       ├── file_handler.py     # JSON read/write helper
│       ├── input_handler.py    # Safe input wrapper
│       └── validators.py       # Basic validators and pause helper
└── tests/                      # Unit tests for models, services, and utilities
    ├── conftest.py            # Pytest fixtures and configuration
    ├── test_models.py         # Model class tests
    ├── test_services.py       # Service layer tests
    └── test_utils.py          # Utility function tests
```

## Requirements

- Python 3.13+
- [Poetry](https://python-poetry.org/)

## Installation

```bash
git clone https://github.com/JoeBright1619/library_inventory_management.git
cd library_inventory_management
poetry install
poetry activate  # optional
```

## Usage

```bash
poetry run python main.py
```

Menu highlights:

- **Manage Books**: add physical, electronic, or audio titles; auto-link existing authors.
- **Manage Authors**: seed author bios before cataloguing titles.
- **Manage Borrowers / Loan & Return**: ensure items aren’t double-loaned.
- **Search / Filter**: find items by title or author.
- **Generate Reports**: inventory snapshot, borrowed vs. available counts, author summaries.

## Data Storage

All persistent records live in `data/`. Back up or reset by copying/clearing the JSON files:

- `books.json`, `ebooks.json`, `audiobooks.json`
- `authors.json`
- `borrows.json`

## Screenshots

- ![Main menu placeholder](docs/screenshots/main-menu.png)

- ![Inventory flow placeholder](docs/screenshots/inventory-flow.png)

- ![Reports placeholder](docs/screenshots/report-summary.png)

## Testing

The project includes comprehensive unit tests covering models, services, and utilities. Tests use `pytest` with mocking to avoid modifying actual data files.

### Running Tests

```bash
# Run all tests
poetry run pytest

# Run with verbose output
poetry run pytest -v

# Run with coverage report
poetry run pytest --cov=src/library_inventory_management --cov-report=html

# Run specific test file
poetry run pytest tests/test_models.py

# Run specific test class or function
poetry run pytest tests/test_models.py::TestBook
```

### Test Coverage

The test suite includes:

- **Model Tests** (`tests/test_models.py`): Tests for `Book`, `EBook`, `AudioBook`, `Author`, `Borrow`, and `LibraryResource` classes, including validation, equality, and string representations.

- **Service Tests** (`tests/test_services.py`): Tests for `InventoryService`, `LoanService`, and `ReportService`, covering CRUD operations, search functionality, borrowing workflows, and reporting features.

- **Utility Tests** (`tests/test_utils.py`): Tests for `FileHandler`, validation functions, and input handling utilities.

- **Test Fixtures** (`tests/conftest.py`): Shared fixtures for sample data and mocked services used across test files.

All tests use mocking to isolate units and avoid side effects on the actual `data/` directory.

## Roadmap Ideas

- Richer search filters (year, format, availability)
- Due dates and overdue reporting
- Input validation & type hints throughout menus
- Optional database backend (SQLite/PostgreSQL)
- Packaging as a standalone executable (`pyinstaller`)

---

Contributions and suggestions are welcome—open an issue or submit a PR!
