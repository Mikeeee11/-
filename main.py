import random


class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def info(self):
        print(f"Weapon: {self.name}")
        print(f"Damage: {self.damage}")


class Armor:
    def __init__(self, name, defense):
        self.name = name
        self.defense = defense

    def info(self):
        print(f"Armor: {self.name}")
        print(f"Defense: {self.defense}")


class Enemy:
    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage

    def info(self):
        print(f"\nEnemy: {self.name}")
        print(f"HP: {self.health}")
        print(f"Damage: {self.damage}")

    def attack(self, player):
        damage = max(0, self.damage - player.armor.defense)

        player.health -= damage

        print(f"{self.name} attacks {player.name}!")
        print(f"{player.name} loses {damage} HP!")

        if player.health < 0:
            player.health = 0


class Character:
    def __init__(self, name, magic, weapon, armor):
        self.name = name
        self.magic = magic
        self.weapon = weapon
        self.armor = armor
        self.health = 100

    def info(self):
        print(f"\n=== {self.name} ===")
        print(f"Magic: {self.magic}")
        print(f"HP: {self.health}")
        print(f"Weapon: {self.weapon.name}")
        print(f"Armor: {self.armor.name}")

    def attack(self, enemy):
        damage = random.randint(
            self.weapon.damage - 5,
            self.weapon.damage + 5
        )

        enemy.health -= damage

        print(f"{self.name} attacks {enemy.name} with {self.weapon.name}!")
        print(f"{enemy.name} loses {damage} HP!")

        if enemy.health < 0:
            enemy.health = 0


brush = Weapon("Brush", 18)
malware = Weapon("Malware", 25)

cardboard_armor = Armor("Cardboard Armor", 5)
hacker_hoodie = Armor("Hacker Hoodie", 3)


player1 = Character(
    "Doodle Dude",
    "Paint",
    brush,
    cardboard_armor
)

player2 = Character(
    "Mr. Anonym",
    "Hacks",
    malware,
    hacker_hoodie
)


enemy = Enemy(
    "Henchman of BOB",
    120,
    15
)


player1.info()
enemy.info()

print("\n=== BATTLE START ===")

while enemy.health > 0 and player1.health > 0:

    player1.attack(enemy)

    print(f"{enemy.name} HP: {enemy.health}")

    if enemy.health <= 0:
        print(f"\n{enemy.name} was defeated!")
        break

    enemy.attack(player1)

    print(f"{player1.name} HP: {player1.health}")

    if player1.health <= 0:
        print(f"\n{player1.name} was defeated...")
        break

    print("\n------------------")


print("\n=== GAME OVER ===")