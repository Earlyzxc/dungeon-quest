import matplotlib.pyplot as plt
from models import Player, Item, BASE_EXP
from storage import update_board, load_json, save_json, SAVE_FILE, HISTORY_FILE, LEADERBOARD_FILE
from battle import battle, encounter
from shop import shop_menu

history = load_json(HISTORY_FILE, [])
leaderboard = load_json(LEADERBOARD_FILE, [])
data = load_json(SAVE_FILE, None)

print("WELCOME TO THE DUNGEON QUEST! ")
print()

if data is not None:
    try:
        player = Player.from_dict(data)
        print(f"Welcome Back {player.name}!")
    except KeyError:
        data = None

if data is None:

    print("No valid save file. Starting new game...")
    while True:
        name = input("What's your name adventurer?: ").strip()
        if not name:
            print("Please! Enter your name")
            continue
        break
    player = Player(name)
    for i in range(3):
        player.inventory.append(Item("Healing Potion", "potion", 20, heal=5) )

while True:

    print()
    print("1. Raid Dungeon (WIP)")
    print("2. View Stats")
    print("3. View Inventory")
    print("4. Save Game")
    print("5. View Chart")
    print("6. Shop")
    print("7. Exit")

    try: 
        choice = int(input("Enter a number: "))
    except ValueError:
        print("That's not a number! Please Try again")
        continue

    if choice == 1:
        monster = encounter()
        battle(player, monster, history)
    elif choice == 2:
        print(f"Name: {player.name}")
        print(f"Attack: {player.attack}")
        print(f"Hp: {player.hp}/{player.max_hp}")
        print(f"Gold: {player.gold}")
        print(f"Level: {player.level}")
        print(f"Exp: {player.exp}/{BASE_EXP * player.level}")
    elif choice == 3:
        shown = []
        if not player.inventory:
            print("Bag is empty")
        else:
            for item in player.inventory:
                if item.name in shown:
                    continue

                print(f"{item.name} x{player.count_item(item.name)}")
                shown.append(item.name)
    elif choice == 4:
        save_json(HISTORY_FILE, history)
        update_board(leaderboard, player.name, player.level, player.gold)
        save_json(SAVE_FILE, player.to_dict())
        save_json(LEADERBOARD_FILE, leaderboard)
        print("Saved Game")
    elif choice == 5:
        if not history:
            print("No data yet!")
        else:
            fights = []
            gold = []
            exp = []
            running = 0
            total_gold = []
            for record in history:
                fights.append(record['fight'])
                gold.append(record['gold'])
                exp.append(record['exp'])
                running = running + record['gold']
                total_gold.append(running)
            plt.plot(fights, gold, marker = 'o', label = "Gold")
            plt.plot(fights, exp, marker = 'o', label = "Exp")
            plt.plot(fights, total_gold, marker='o', label="Total Gold")
            plt.xlabel("Fights")
            plt.xticks(fights)
            plt.ylabel("Amount")
            plt.title("Gold, Exp and Total Gold")
            plt.legend()
            plt.show()

    elif choice == 6:
        shop_menu(player)
    elif choice == 7:
        print("Thank you for playing!")
        break
    else:
        print("Invalid number")