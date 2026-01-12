#!/usr/bin/env python3

class Inventory:
    def __init__(self, owner_name):
        self.owner = owner_name
        self.items = dict()

    def add_item(self, name, item_type, rarity, value, quantity):
        if name in self.items:
            self.items[name]["quantity"] += quantity
        else:
            self.items[name] = {
                "type": item_type,
                "rarity": rarity,
                "value": value,
                "quantity": quantity
            }

    def get_stats(self):
        total_items = 0
        total_value = 0
        categories = dict()

        for details in self.items.values():
            qty = details.get("quantity", 0)
            val = details.get("value", 0)
            cat = details.get("type", "unknown")

            total_items += qty
            total_value += (qty * val)

            if cat not in categories:
                categories[cat] = 0
            categories[cat] += qty

        return total_items, total_value, categories

    def display(self):
        print(f"=== {self.owner}'s Inventory ===")
        t_items, t_val, cats = self.get_stats()

        for name, details in self.items.items():
            print(f"{name} ({details['type']}, {details['rarity']}): "
                  f"{details['quantity']}x @ {details['value']} gold each = "
                  f"{details['quantity'] * details['value']} gold")

        print(f"\nInventory value: {t_val} gold")
        print(f"Item count: {t_items} items")

        cat_str = [f"{k}({v})" for k, v in cats.items()]
        print(f"Categories: {', '.join(cat_str)}")

    def transfer_to(self, target_inv, item_name, amount):
        if item_name not in self.items:
            print(f"Error: {item_name} not found in {self.owner}'s inventory.")
            return False

        if self.items[item_name]["quantity"] < amount:
            print(f"Error: {self.owner} does not have enough {item_name}.")
            return False

        self.items[item_name]["quantity"] -= amount
        item_data = self.items[item_name]

        target_inv.add_item(
            name=item_name,
            item_type=item_data["type"],
            rarity=item_data["rarity"],
            value=item_data["value"],
            quantity=amount
        )
        return True


class InventoryManager:

    @staticmethod
    def analyze(inventories):
        print("=== Inventory Analytics ===")
        max_val = -1
        richest = ""
        max_items = -1
        hoarder = ""
        rare_items = []
        rare_keys = ["rare", "legendary"]

        for inv in inventories:
            t_items, t_val, _ = inv.get_stats()

            if t_val > max_val:
                max_val = t_val
                richest = inv.owner

            if t_items > max_items:
                max_items = t_items
                hoarder = inv.owner

            for name, details in inv.items.items():
                if details.get("rarity") in rare_keys:
                    if name not in rare_items:
                        rare_items.append(name)

        print(f"Most valuable player: {richest} ({max_val} gold)")
        print(f"Most items: {hoarder} ({max_items} items)")
        print(f"Rarest items: {', '.join(rare_items)}")


def main():
    print("=== Player Inventory System ===\n")

    alice = Inventory("Alice")
    bob = Inventory("Bob")

    alice.add_item("sword", "weapon", "rare", 500, 1)
    alice.add_item("potion", "consumable", "common", 50, 5)
    alice.add_item("shield", "armor", "uncommon", 200, 1)

    bob.add_item("magic_ring", "accessory", "legendary", 0, 1)

    alice.display()

    print("\n=== Transaction: Alice gives Bob 2 potions ===\n")
    if alice.transfer_to(bob, "potion", 2):
        print("Transaction successful!")

    print("\n=== Updated Inventories ===\n")
    print(f"{alice.owner} potions: {alice.items['potion']['quantity']}")
    if "potion" in bob.items:
        print(f"{bob.owner} potions: {bob.items['potion']['quantity']}")

    print("")
    InventoryManager.analyze([alice, bob])


if __name__ == "__main__":
    main()
