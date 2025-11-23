def safe_input(prompt):
    try:
        return input(prompt)
    except KeyboardInterrupt:
        print("\nInput cancelled.")
        return None
