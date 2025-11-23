from abc import ABC, abstractmethod

class LibraryResource(ABC):
    def __init__(self, title, year):
        self.title = title
        self.year = year

    @abstractmethod
    def get_details(self):
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(title={self.title!r}, year={self.year})"

    def __eq__(self, other):
        return (
            isinstance(other, LibraryResource)
            and self.title == other.title
            and self.year == other.year
        )
