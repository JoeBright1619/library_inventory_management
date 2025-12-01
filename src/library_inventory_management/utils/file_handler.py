import json
from pathlib import Path

class FileHandler:
    """Utility wrapper for JSON-based storage in the local `data` folder."""

    def __init__(self, path=None, filename=None):
        if path is None:
            self.path = Path("data") / filename
        else:
            self.path = Path(path)

        self.path.parent.mkdir(exist_ok=True)

        if not self.path.exists():
            self.write([])


    def read(self):
        """Return the parsed JSON contents for the configured file."""
        with open(self.path, "r") as f:
            return json.load(f)

    def write(self, data):
        """Persist Python data structures as JSON."""
        with open(self.path, "w") as f:
            json.dump(data, f, indent=4)
