def validate_string(value, field):
    """Ensure a field value is a non-empty string."""
    if not value or not isinstance(value, str):
        raise ValueError(f"{field} must be a non-empty string.")

def pause():
    """Standard pause prompt used across CLI menus."""
    input("\nPress Enter to continue...")