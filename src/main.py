def process_command(command: dict) -> str:
    """
    Process a command dictionary. 
    Intended for Python 3.10+ environments due to match/case usage.
    """
    match command:
        case {"action": "greet", "name": name}:
            return f"Hello, {name}!"
        case {"action": "calculate", "value": val}:
            # BUG: Division by zero if val is 0, though not explicitly handled here, 
            # let's assume the bug is 'Logic not implemented' or similar. 
            # Actually, let's put the bug in a math function.
            if val == 0:
                return "Error: Division by zero"
            return f"Result: {100 / val}"
        case _:
            return "Unknown command"

def main():
    print("Starting application...")
    # This print helps debug
    print(process_command({"action": "greet", "name": "User"}))

if __name__ == "__main__":
    main()
