import random
RUN_CHANCE = 70
HP_RESTORE = 5
LOST_GOLD = 5
CRIT_CHANCE = 15
CRIT_MULTIPLIER = 2
BASE_EXP = 20
ATTACK_PER_LEVEL = 5
HP_PER_LEVEL = 10

print("WELCOME TO THE DUNGEON QUEST! ")
print()
while True:
    name = input("What's your name adventurer?: ").strip()

    if not name:
        print("Please! Enter your name")
        continue

    break

stats = {
    "name": name,
    "attack": 15,
    "maxHP":100,
    "hp": 100,
    "gold": 0,
    "inventory": ["Healing Potion", "Healing Potion", "Healing Potion"],
    "level": 1,
    "exp": 0
}

monsters = [
    {
        "name": "slime",
        "attack": 5,
        "maxHP":75,
        "hp": 75,
        "gold": 10,
        "drops": ["Small goo", "Big goo", "Huge goo"],
        "xp": 5
    },
    {
        "name": "goblin",
        "attack": 10,
        "maxHP":40,
        "hp": 40,
        "gold": 15,
        "drops": ["Small goblin ear", "Big goblin ear", "Huge goblin ear"],
        "xp": 10
    },
    {
        "name": "skeleton",
        "attack": 15,
        "maxHP":30,
        "hp": 30,
        "gold": 20,
        "drops": ["Small bone", "Big bone", "Huge bone"],
        "xp": 15
    }
]

def encounter():
    monster = random.choice(monsters)
    print(f"wild {monster['name']} has appeared! ")
    return monster


def battle(monster):
    print()
    monster = monster.copy()
    print(f"Battle started against {monster['name']}!")

    print(f"Your HP: {stats['hp']}")
    print(f"Enemy HP: {monster['hp']}")
    print()

    while True:
        print("PICK YOUR TURN")
        print("1. Attack")
        print("2. Heal")
        print(f"3. Run ({RUN_CHANCE}%)")

        try:
            choice = int(input("Enter your action: "))
        except ValueError:
            print("It's not a number")
            continue

        if choice == 1:
            damage = stats["attack"]
            if random.randint(1,100) <= CRIT_CHANCE:
                damage = damage * CRIT_MULTIPLIER
                print(f"Your attack crits and dealt {damage} damage")
            else:
                print(f"You attacked and dealt {damage} damage")
            monster['hp'] = max(monster['hp'] - damage, 0)
            print(f"Enemy has {monster['hp']} hp left")
            if monster['hp'] <= 0:
                print(f"{monster['name']} has been slain")
                stats["exp"] = stats["exp"] + monster['xp']
                print(f"You gained {monster['xp']} exp")
                print(f"You earned {monster['gold']} gold")
                drops = random.choices(monster["drops"],weights=[96, 3, 1], k=1)
                print(f"The monster dropped {drops[0]}")
                stats['inventory'].append(drops[0])
                stats['gold'] = stats["gold"] + monster['gold']
                exp_needed = BASE_EXP * stats["level"]
                if stats["exp"] >= exp_needed:
                    stats["level"] = stats['level'] + 1
                    stats["attack"] = stats["attack"] + ATTACK_PER_LEVEL
                    stats["maxHP"] = stats["maxHP"] + HP_PER_LEVEL
                    stats['exp'] = stats["exp"] - exp_needed
                    stats["hp"] = stats["maxHP"]
                    print(f"You levelled up! you are now level {stats['level']}")
                    print(f"Name: {stats['name']}")
                    print(f"Attack: {stats['attack']}")
                    print(f"Hp: {stats['hp']}/{stats['maxHP']}")

                print(f"You have now {stats['exp']}/{BASE_EXP * stats['level']} exp")
                break
        elif choice == 2:
            if stats["inventory"].count("Healing Potion") <= 0:
                print("You ran out of healing potion! ")
                continue
            elif stats['hp'] == stats["maxHP"]:
                print("Your hp is full!")
                continue
            else:
                stats['hp'] = min(stats["hp"] + HP_RESTORE, stats["maxHP"])
                print(f"You healed now you have {stats['hp']} hp")
                stats["inventory"].remove("Healing Potion")
                hp_potion = stats["inventory"].count("Healing Potion")
                if hp_potion <= 0:
                    print("You dont have healing potion left")
                else:
                    print(f"You only have {hp_potion} healing potion left")
        elif choice == 3:
            if random.randint(1, 100) <= RUN_CHANCE:
                print("You successfully ran away!")
                break
            else:
                print("Failed to escape!")
        else:
            print("Invalid Input!")
            continue

        print()
        print(f"You received {monster['attack']} damage!")
        stats["hp"] = max(stats["hp"] - monster['attack'], 0)
        print(f"Your remaining HP: {stats['hp']}")

        if stats['hp'] <= 0:
            print("You died! Better luck next time!")
            print()

            gold_to_lose = min(stats['gold'], LOST_GOLD)
            stats["gold"] -= gold_to_lose

            print(f"You lost: {gold_to_lose} gold")
            print(f"Remaining Gold: {stats['gold']}")

            stats['hp'] = stats["maxHP"]
            break

while True:

    print()
    print("1. Raid Dungeon (WIP)")
    print("2. View Stats")
    print("3. View Inventory")
    print("4. Exit")

    try: 
        choice = int(input("Enter a number: "))
    except ValueError:
        print("That's not a number! Please Try again")
        continue

    if choice == 1:
        monster = encounter()
        battle(monster)
    elif choice == 2:
        print(f"Name: {stats['name']}")
        print(f"Attack: {stats['attack']}")
        print(f"Hp: {stats['hp']}/{stats['maxHP']}")
        print(f"Gold: {stats['gold']}")
        print(f"Level: {stats['level']}")
        print(f"Exp: {stats['exp']}/{BASE_EXP * stats['level']}")
    elif choice == 3:
        shown = []
        if not stats["inventory"]:
            print("Bag is empty")
        else:
            for item in stats["inventory"]:
                if item in shown:
                    continue
                else:
                    print(f"{item} x{stats['inventory'].count(item)}")
                    shown.append(item)
                    
    elif choice == 4:
        print("Thank you for playing!")
        break
    else:
        print("Invalid number")