class Author:
    def __init__(self, name, bio=""):
        self.name = name
        self.bio = bio

    def __repr__(self):
        return f"Author(name={self.name!r}, bio={self.bio!r})"

    def __eq__(self, other):
        return isinstance(other, Author) and self.name == other.name
