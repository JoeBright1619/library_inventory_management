class Author:
    def __init__(self, name, nationality=None):
        self.name = name
        self.nationality = nationality

    def __repr__(self):
        return f"Author(name={self.name!r}, nationality={self.nationality!r})"

    def __eq__(self, other):
        return isinstance(other, Author) and self.name == other.name
