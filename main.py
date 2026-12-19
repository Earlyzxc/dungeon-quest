import random
import copy
import json
import matplotlib.pyplot as plt

RUN_CHANCE = 70
HP_RESTORE = 5
LOST_GOLD = 5
CRIT_CHANCE = 15
CRIT_MULTIPLIER = 2
BASE_EXP = 20
ATTACK_PER_LEVEL = 5
HP_PER_LEVEL = 10
SAVE_FILE = "save.json"
HISTORY_FILE = "history.json"
LEADERBOARD_FILE = 'leaderboard.json'

class Character:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack

    def take_damage(self, amount):
        print(f"{self.name} takes {amount} damage")
        self.hp = max(self.hp - amount, 0)
    
    def is_dead(self):
         return self.hp <= 0

class Monster(Character):
    def __init__(self, name, hp, attack, gold, exp, drops):
        super().__init__(name, hp, attack)
        self.gold = gold
        self.exp = exp
        self.drops = drops

    def introduce(self):
        print(f"Wild {self.name} has appeared!")


class Player(Character):
    def __init__(self, name):
        super().__init__(name, 100, 15)
        self.max_hp = 100
        self.gold = 0
        self.level = 1
        self.exp = 0
        self.inventory = []

    def heal(self):
        if "Healing Potion" not in self.inventory:
            print("You have 0 Healing Potion")
            return False
        if self.hp == self.max_hp:
            print("You have full hp")
            return False

        self.hp = min(self.hp + HP_RESTORE, self.max_hp)
        print(f"You healed now you have {self.hp} hp")
        self.inventory.remove("Healing Potion")
        hp_potion = self.inventory.count("Healing Potion")
        if hp_potion <= 0:
            print("You dont have healing potion left")
        else:
            print(f"You only have {hp_potion} healing potion left")
        return True
    
    def gain_exp(self, amount):
        self.exp = self.exp + amount
        while self.exp >= BASE_EXP * self.level:
            self.exp =  self.exp - (BASE_EXP * self.level)
            self.attack = self.attack + ATTACK_PER_LEVEL
            self.max_hp = self.max_hp + HP_PER_LEVEL
            self.level = self.level + 1
            self.hp = self.max_hp
            print(f"You levelled up! you are now level {self.level}")
            print(f"Attack: {self.attack}")
            print(f"Hp: {self.hp}/{self.max_hp}")

    def to_dict(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "max_hp": self.max_hp,
            "attack": self.attack,
            "gold": self.gold,
            "level": self.level,
            "exp": self.exp,
            "inventory": self.inventory
        }

    @classmethod
    def from_dict(cls, data):
        player = cls(data['name'])
        player.hp = data['hp']
        player.max_hp = data['max_hp']
        player.attack = data['attack']
        player.gold = data['gold']
        player.level = data['level']
        player.exp = data['exp']
        player.inventory = data['inventory']
    
        return player

def update_board(board, name, level, gold):
    for entry in board:
        if entry['name'] == name:
            entry['level'] = level
            entry['gold'] = gold
            return
    board.append({"name": name, "level": level, "gold": gold})

print("WELCOME TO THE DUNGEON QUEST! ")
print()

try:
    with open(SAVE_FILE, 'r') as file:
        player = Player.from_dict(json.load(file))
    print(f"Welcome Back {player.name}!")
except (FileNotFoundError, json.JSONDecodeError, KeyError):
    print("No valid save file. Starting new game...")
    while True:
        name = input("What's your name adventurer?: ").strip()
        if not name:
            print("Please! Enter your name")
            continue
        break
    player = Player(name)
    for i in range(3):
        player.inventory.append("Healing Potion")

try:
    with open(HISTORY_FILE, 'r') as file:
        history = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    history = []

try:
    with open(LEADERBOARD_FILE, 'r') as file:
        leaderboard = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    leaderboard = []

monsters = [
    Monster("slime", 75, 5, 10, 5, ["Small goo", "Big goo", "Huge goo"]),
    Monster("goblin", 40, 10, 15, 10, ["Small goblin ear", "Big goblin ear", "Huge goblin ear"]),
    Monster("skeleton", 30, 15, 20, 15, ["Small bone", "Big bone", "Huge bone"])
]

def encounter():
    monster = random.choice(monsters)
    monster.introduce()
    return monster


def battle(monster):
    print()
    monster = copy.copy(monster)
    print(f"Your HP: {player.hp}")
    print(f"Enemy HP: {monster.hp}")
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
            damage = player.attack
            if random.randint(1,100) <= CRIT_CHANCE:
                damage = damage * CRIT_MULTIPLIER
                print("Critical Hit!")
            monster.take_damage(damage)
            print(f"Enemy has {monster.hp} hp left")
            if monster.is_dead():
                print(f"{monster.name} has been slain")
                print(f"You earned {monster.gold} gold")
                drops = random.choices(monster.drops,weights=[96, 3, 1], k=1)
                print(f"The monster dropped {drops[0]}")
                player.inventory.append(drops[0])
                player.gold = player.gold + monster.gold
                print(f"You gained {monster.exp} exp")
                player.gain_exp(monster.exp)
                print(f"You have now {player.exp}/{BASE_EXP * player.level} exp")
                history.append({
                    'fight': len(history) + 1,
                    'gold': monster.gold,
                    'exp': monster.exp
                })
                break
        elif choice == 2:
            if not player.heal():
                continue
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
        player.take_damage(monster.attack)
        print(f"Your remaining HP: {player.hp}")

        if player.is_dead():
            print("You died! Better luck next time!")
            print()

            gold_to_lose = min(player.gold, LOST_GOLD)
            player.gold -= gold_to_lose

            print(f"You lost: {gold_to_lose} gold")
            print(f"Remaining Gold: {player.gold}")

            player.hp = player.max_hp
            break

while True:

    print()
    print("1. Raid Dungeon (WIP)")
    print("2. View Stats")
    print("3. View Inventory")
    print("4. Save Game")
    print("5. View Chart")
    print("6. Exit")

    try: 
        choice = int(input("Enter a number: "))
    except ValueError:
        print("That's not a number! Please Try again")
        continue

    if choice == 1:
        monster = encounter()
        battle(monster)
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
                if item in shown:
                    continue
                else:
                    print(f"{item} x{player.inventory.count(item)}")
                    shown.append(item)
    elif choice == 4:
        with open(SAVE_FILE, "w") as file:
            json.dump(player.to_dict(), file)
        with open(HISTORY_FILE, 'w') as file:
            json.dump(history, file)
        update_board(leaderboard, player.name, player.level, player.gold)
        with open(LEADERBOARD_FILE, 'w') as file:
            json.dump(leaderboard, file)
        print("Game Saved")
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
        print("Thank you for playing!")
        break
    else:
        print("Invalid number")