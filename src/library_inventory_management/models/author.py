class Author:
    """Simple data carrier describing the person responsible for a title."""

    def __init__(self, name, bio=""):
        """Store the identifying name and an optional biography snippet."""
        self.name = name
        self.bio = bio

    def __repr__(self):
        return f"Author(name={self.name!r}, bio={self.bio!r})"

    def __eq__(self, other):
        """Two authors are the same if their names match."""
        return isinstance(other, Author) and self.name == other.name
