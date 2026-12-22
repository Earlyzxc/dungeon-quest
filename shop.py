from models import Item
import copy

shop_items = [
    Item("Big Healing Potion", "potion", 30, heal=15),
    Item("Healing Potion", "potion", 20, heal=5),
    Item("Sword", "weapon", 50)
]

def show_shop(player):
    print(f"Hi {player.name}, You have {player.gold} gold")
    for i, item in enumerate(shop_items, start=1):
        print(f"{i}. {item.name} - {item.value} gold")

def buy_item(player):
    try:
        choice = int(input("Enter a Number: "))
    except ValueError:
        print("Not a number, try again")
        return

    if choice == 0:
        return
    if choice < 1 or choice > len(shop_items):
        print("That item is not in the shop")
        return

    item = shop_items[choice - 1]
    if player.gold < item.value:
        print("Not enough gold")
        return

    player.gold = player.gold - item.value
    player.inventory.append(copy.copy(item))
    print(f"You bought {item.name}")

def show_inventory(player):
    print("\n========== INVENTORY ==========")
    print(f"Hello {player.name}, you have {player.gold} gold")

    unique_items = []

    for item in player.inventory:
        if item.name not in [i.name for i in unique_items]:
            unique_items.append(item)

    if not unique_items:
        print("Your inventory is empty")
        return

    for i, item in enumerate(unique_items, start=1):
        quantity = player.count_item(item.name)
        print(f"{i}. {item.name} x{quantity}")


def sell_item(player):
    unique_items = []

    for item in player.inventory:
        if item.name not in [i.name for i in unique_items]:
            unique_items.append(item)

    if not unique_items:
        print("Your inventory is empty!")
        return

    print("\n========== SELL ITEMS ==========")

    for i, item in enumerate(unique_items, start=1):
        quantity = player.count_item(item.name)
        print(f"{i}. {item.name} x{quantity} - {item.value} gold each")

    try:
        choice = int(input("Enter a Number: "))
    except ValueError:
        print("Not a number! Try again.")
        return

    if choice == 0:
        return

    if choice < 1 or choice > len(unique_items):
        print("That item is not in your inventory")
        return

    item = unique_items[choice - 1]
    available = player.count_item(item.name)

    try:
        quantity = int(input("How many would you like to sell? "))
    except ValueError:
        print("Please enter a number!")
        return

    if quantity <= 0 or quantity > available:
        print("Invalid quantity!")
        return

    confirmation = input(
        f"Sell {quantity} {item.name}(s)? (y/n): "
    ).lower()

    if confirmation == 'y':
        for _ in range(quantity):
            player.inventory.remove(item)

        sell_price = item.value // 2
        total_price = sell_price * quantity
        player.gold += total_price

        print(f"You sold {quantity} {item.name}(s) for {total_price} gold!")

    elif confirmation == 'n':
        print("Selling cancelled!")

    else:
        print("Invalid input!")


def shop_menu(player):
    while True:
        print("\n ========TRAVELLING MERCHANT========")
        print(f"Merchant: Welcome, {player.name}!")
        print(f"Your Gold, {player.gold}")
        print("----------------------------")
        print("1. Buy items")
        print("2. Sell Items")
        print("3. Check Inventory")
        print("4. Leave Shop")
        print("----------------------------")

        try:
            choice = int(input("What would you like to do? (1-4): "))
        except ValueError:
            print("Please Enter a number")
            continue

        if choice == 1:
            show_shop(player)
            buy_item(player)

        elif choice == 2:
            show_inventory(player)
            if player.inventory:
                sell_item(player)

        elif choice == 3:
            show_inventory(player)

        elif choice == 4:
            print("Merchant: Comeback anytime!")
            break

        else:
            print("Invalid option")

