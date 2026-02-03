import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    """
    Parses a list of command-line arguments into an inventory dictionary.

    Expected format: "item_name:quantity" (e.g., "sword:1").

    Args:
        args (list[str]): The list of arguments from sys.argv.

    Returns:
        dict[str, int]: A dictionary mapping item names to quantities.
    """
    inventory: dict[str, int] = {}

    for arg in args:
        try:
            if ':' not in arg:
                print(f"Warning: Skipping invalid format '{arg}'"
                      "(expected name:qty)")
                continue

            name, qty_str = arg.split(':', 1)
            quantity = int(qty_str)

            current_qty = inventory.get(name, 0)
            inventory.update({name: current_qty + quantity})

        except ValueError:
            print(f"Warning: Invalid quantity in '{arg}'")

    return inventory


def analyze_inventory(inventory: dict[str, int]) -> None:
    """
    Analyzes and displays inventory statistics.

    Shows total items, unique types, abundance percentages, categories,
    and management suggestions.

    Args:
        inventory (dict[str, int]): The inventory to analyze.
    """
    print("=== Inventory System Analysis ===")

    total_items = sum(inventory.values())
    unique_types = len(inventory)

    print(f"Total items in inventory: {total_items}")
    print(f"Unique item types: {unique_types}")

    print("\n=== Current Inventory ===")

    sorted_items = sorted(inventory.items(), key=lambda x: x[1], reverse=True)

    for item, qty in sorted_items:
        percentage = (qty / total_items * 100) if total_items > 0 else 0
        print(f"{item}: {qty} units ({percentage:.1f}%)")

    print("\n=== Inventory Statistics ===")
    if sorted_items:
        print(f"Most abundant: {sorted_items[0][0]}"
              f"({sorted_items[0][1]} units)")
        print(f"Least abundant: {sorted_items[-1][0]}"
              f"({sorted_items[-1][1]} units)")

    print("\n=== Item Categories ===")

    moderate = {k: v for k, v in inventory.items() if v >= 5}
    scarce = {k: v for k, v in inventory.items() if v < 5}

    if moderate:
        print(f"Moderate: {moderate}")
    if scarce:
        print(f"Scarce: {scarce}")

    print("\n=== Management Suggestions ===")
    restock = [k for k, v in inventory.items() if v < 2]
    print(f"Restock needed: {restock}")


def demo_dict_features(inventory: dict[str, int]) -> None:
    """
    Demonstrates various dictionary methods required by the subject.

    Shows usage of keys(), values(), items(), and 'in' operator.
    """
    print("\n=== Dictionary Properties Demo ===")
    print(f"Dictionary keys: {list(inventory.keys())}")
    print(f"Dictionary values: {list(inventory.values())}")

    print("\nSample lookup")
    test_item = "sword"
    has_item = test_item in inventory
    print(f"'{test_item}' in inventory: {has_item}")


def main() -> None:
    """
    Entry point for the Inventory System.
    """
    if len(sys.argv) < 2:
        print(f"Usage: python3 {sys.argv[0]} item1:qty item2:qty ...")
        print("Example: python3 ft_inventory_system.py sword:1 potion:5")
        return

    inventory = parse_inventory(sys.argv[1:])

    if not inventory:
        print("No valid items provided.")
        return

    analyze_inventory(inventory)
    demo_dict_features(inventory)


if __name__ == "__main__":
    main()
