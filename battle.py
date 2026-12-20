import random
import copy
from models import Monster, BASE_EXP

RUN_CHANCE = 70
LOST_GOLD = 5
CRIT_CHANCE = 15
CRIT_MULTIPLIER = 2

monsters = [
    Monster("slime", 75, 5, 10, 5, ["Small goo", "Big goo", "Huge goo"]),
    Monster("goblin", 40, 10, 15, 10, ["Small goblin ear", "Big goblin ear", "Huge goblin ear"]),
    Monster("skeleton", 30, 15, 20, 15, ["Small bone", "Big bone", "Huge bone"])
]

def encounter():
    monster = random.choice(monsters)
    monster.introduce()
    return monster

def battle(player, monster, history):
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
