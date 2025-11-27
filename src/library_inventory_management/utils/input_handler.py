def safe_input(prompt):
    """Wrap the built-in input to gracefully handle Ctrl+C interruptions."""
    try:
        return input(prompt)
    except KeyboardInterrupt:
        print("\nInput cancelled.")
        return None
