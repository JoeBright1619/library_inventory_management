from abc import ABC, abstractmethod

class LibraryResource(ABC):
    """Abstract base type for every item that can exist in the library."""

    def __init__(self, title, year):
        """Store the shared metadata for any resource variant."""
        self.title = title
        self.year = year

    @abstractmethod
    def get_details(self):
        """Return a human-readable description of the resource."""
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(title={self.title!r}, year={self.year})"

    def __eq__(self, other):
        """Resources are equal when they share the same title and year."""
        return (
            isinstance(other, LibraryResource)
            and self.title == other.title
            and self.year == other.year
        )
