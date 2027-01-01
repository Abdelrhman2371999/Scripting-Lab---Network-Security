#!/usr/bin/env python3
"""Interactive list manager. Refactored version of list_manager.py."""

MENU = """
1. Add an item
2. Remove an item
3. Show all items
4. Clear the list
5. Exit"""


def add_item(items: list[str]) -> None:
    item = input("Item to add: ").strip()
    if item:
        items.append(item)
        print(f"Added '{item}'.")
    else:
        print("Nothing to add.")


def remove_item(items: list[str]) -> None:
    item = input("Item to remove: ").strip()
    if item in items:
        items.remove(item)
        print(f"Removed '{item}'.")
    else:
        print("Item not found.")


def show_items(items: list[str]) -> None:
    if not items:
        print("The list is empty.")
    for number, item in enumerate(items, start=1):
        print(f"{number}. {item}")


def clear_items(items: list[str]) -> None:
    items.clear()
    print("List cleared.")


ACTIONS = {"1": add_item, "2": remove_item, "3": show_items, "4": clear_items}


def main() -> None:
    items: list[str] = []
    while True:
        print(MENU)
        choice = input("Choose 1-5: ").strip()
        if choice == "5":
            print("Goodbye!")
            return
        action = ACTIONS.get(choice)
        if action:
            action(items)
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
