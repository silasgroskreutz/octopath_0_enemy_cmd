import csv
import re
import os
def load_enemies(csv_path):
    """
    Read the enemy CSV and return a list of dictionaries.
    csv.DictReader reads each row as a dict using the header row
    (Name, Area, Weaknesses, ...) as keys. This lets us access
    fields by name instead of by index, which is much more readable.
    We also return the column headers so we can display them nicely.
    """
    enemies = []
    with open(csv_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        enemies = list(reader)
    return enemies, reader.fieldnames
def print_enemy(enemy):
    """
    Pretty-print a single enemy record as key: value pairs.
    csv.DictReader gives us a plain dict, so we just iterate over items.
    """
    for key, value in enemy.items():
        print(f"  {key}: {value}")
    print()  # blank line after each enemy for readability
def search_enemies(enemies, search_term):
    """
    Search enemy Name field using a regex pattern (case-insensitive).
    re.search() returns a Match object if the pattern is found anywhere
    in the string — so 'wolf' matches 'Wolf', 'Dire Night Raven', etc.
    Use re.IGNORECASE so the user doesn't have to match case exactly.
    We loop through every enemy and collect matches, then return the list.
    Returning data (instead of printing directly) is good design — it lets
    the caller decide what to do with results (print, count, etc.).
    """
    pattern = re.compile(search_term, re.IGNORECASE)
    return [e for e in enemies if pattern.search(e['Name'])]
def print_banner():
    """Display the ASCII art banner. Uses a helper to avoid crashing if the file is missing."""
    banner_path = 'ascii-art.txt'
    if os.path.exists(banner_path):
        with open(banner_path, 'r', encoding='utf-8') as f:
            print(f.read())
def print_instructions():
    """Show available commands."""
    print("Available commands:")
    print("  <name>   — Search for an enemy by name (regex supported)")
    print("  list     — List all enemies")
    print("  areas    — List all unique areas")
    print("  help     — Show this message")
    print("  quit     — Exit the program")
    print()
def list_unique_areas(enemies):
    """
    Demonstrate a second query pattern: collecting unique values.
    Using a dict as an ordered set (Python 3.7+ guarantees dict ordering).
    """
    areas = []
    for enemy in enemies:
        area = enemy['Area']
        if area not in areas:
            areas.append(area)
    print(f"Found {len(areas)} unique areas:\n")
    for area in areas:
        print(f"  - {area}")
def main():
    csv_path = 'enemy_list.csv'
    # Load data once at startup — cheaper than re-reading the file on every search.
    # If the file is missing or corrupt, fail fast with a clear message.
    try:
        enemies, fields = load_enemies(csv_path)
    except FileNotFoundError:
        print(f"Error: '{csv_path}' not found. Make sure it's in the same directory as this script.")
        return
    except Exception as e:
        print(f"Error reading '{csv_path}': {e}")
        return
    print_banner()
    print(f"Loaded {len(enemies)} enemies.\n")
    print_instructions()
    # Main loop — keeps the program running until the user quits.
    # This is more useful than searching once and exiting.
    while True:
        user_input = input("Search enemy name (or command): ").strip()
        if not user_input:
            # Ignore empty input — prevents accidental submits
            continue
        # Parse commands — simple string matching works fine here
        # since commands are short and self-contained.
        if user_input.lower() == 'quit':
            print("Goodbye!")
            break
        elif user_input.lower() == 'help':
            print_instructions()
        elif user_input.lower() == 'list':
            print(f"\n--- All {len(enemies)} Enemies ---\n")
            for enemy in enemies:
                print(f"  {enemy['Name']}  |  {enemy['Area']}  |  HP: {enemy['HP']}")
        elif user_input.lower() == 'areas':
            list_unique_areas(enemies)
        else:
            # Treat as a search term — regex lets users type partial names
            # e.g. "wolf" matches "Wolf", "Dire Night Raven" (has 'wolf' in it), etc.
            results = search_enemies(enemies, user_input)
            if not results:
                print(f"No enemies found matching '{user_input}'.\n")
            else:
                print(f"\n--- Found {len(results)} match(es) ---\n")
                for enemy in results:
                    print_enemy(enemy)
if __name__ == '__main__':
    main()