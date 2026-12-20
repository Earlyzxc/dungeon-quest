HP_RESTORE = 5
BASE_EXP = 20
ATTACK_PER_LEVEL = 5
HP_PER_LEVEL = 10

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