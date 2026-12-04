import sys


def try_parse() -> dict[str, int]:
    inventory: dict[str, int] = {}
    for av in sys.argv[1:]:
        data = av.split(":")
        if len(data) != 2 or data[0] == "":
            print(f"Error - invalid parameter '{av}'")
            continue
        if data[0] in inventory:
            print(f"Redundant item '{data[0]}' - discarding")
            continue
        try:
            inventory[data[0]] = int(data[1])
        except ValueError as e:
            print(f"Quantity error for '{data[0]}': {e}")
    return inventory


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory = try_parse()
    print(f"Got inventory: {inventory}")
    items = list(inventory.keys())
    print(f"Item list: {items}")
    totale = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {totale}")

    if items and totale >= 0:
        for item in items:
            result = round(
                (inventory[item] * 100) / totale, 1) if totale > 0 else 0.0
            print(f"Item {item} represents {result}%")

        most_item = items[0]
        less_item = items[0]

        for item in items:
            if inventory[item] > inventory[most_item]:
                most_item = item
            if inventory[item] < inventory[less_item]:
                less_item = item

        print(
            f"Item most abundant: {most_item} "
            f"with quantity {inventory[most_item]}"
        )
        print(
            f"Item least abundant: {less_item} "
            f"with quantity {inventory[less_item]}"
        )

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
