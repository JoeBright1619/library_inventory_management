def validate_string(value, field):
    if not value or not isinstance(value, str):
        raise ValueError(f"{field} must be a non-empty string.")

def pause():
    input("\nPress Enter to continue...")