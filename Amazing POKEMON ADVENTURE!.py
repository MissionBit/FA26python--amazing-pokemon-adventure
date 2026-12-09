import random 
    # The code will be over here. (The enemy fights back code)
def enemy_turn(enemy, chosen_pokemon):
        if enemy.health > 0:
            enemy.attack(chosen_pokemon)
            if chosen_pokemon.health <= 0:
                print("Your pokemon has fainted... GAME OVER YOU LSOE! LOL >:)")

# this is a comment
"""
I think we should make a pokemon like game.
trust me.
We can use if statements, or def __init__
Also,

"""

# I'm going to start coding...
def line():
    print("--"*14)
class Pokemon:
    def __init__(self, name, health, move, damage):
        self.name = name
        self.health = health
        self.max_health = health
        self.move = move
        self.damage = damage


    def attack(self, target):
        print(f"{self.name} uses {self.move}!")
        line()
        target.health -= self.damage
        if target.health < 0:
            target.health = 0
        print(f"{target.name} took {self.damage} damage! Remaining HP:{target.health}")
        line()

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0
            print(f"{self.name} took {amount} damage! Remaining HP: {self.health}")
            line()
        

    def heal(self):
        heal_amount = 15
        self.health += heal_amount
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} has recovered 15 HP! Current HP: {self.health}/{self.max_health}")
        line()

# Giving the player a choice of pokemon to choose from, 
# the pokemon that arent chosen are randomly selected as enemies
line()    
print("Welcome to the Pokemon game! Here are the characters you can choose from:")
print("1. Pikachu")
print("HP: GOOD")
print("DAMAGE: GOOD")
line()
print("Description: A cute, fuzzy ball of electricity. Don't get to close, or you'll feel what a 1,000 volts of electricty does to your body!")
line()
print("2. Squirtle")
print("HP: STRONG")
print("DAMAGE: WEAK")
line()
print("Description: Even though Squirtle is a shy little turtle, his shell is so hard and sturdy, there a rumors that they use him as a cutting board!")
line()
print("3. Charmander")
print("HP: WEAK")
print("DAMAGE: STRONG")
line()
print("Description: He might be small, but he can really pack a punch! Watch out for his fire attacks, or you'll be smelling sizzling meat!")
line()
pikachu = Pokemon("Pikachu", 125, "Thunderbolt", 25)
squirtle = Pokemon("Squirtle", 140, "Water Jet", 10)
charmander = Pokemon("Charmander", 90, "Flamethrower", 30)

character = input("Type 1, 2, or 3 to choose your character: ")
line()

chosen_pokemon = None

if character == "1":
    chosen_pokemon = pikachu
    enemy = random.choice([squirtle, charmander])
elif character == "2":
    chosen_pokemon = squirtle
    enemy = random.choice([pikachu, charmander])
elif character == "3":
    chosen_pokemon = charmander
    enemy = random.choice([squirtle, pikachu])
else: 
    print("Invalid choice! You get pikachu cuz i said so!")
    chosen_pokemon = pikachu
    enemy = random.choice([squirtle, charmander])
    # ETHAN: do we need to set enemy here if we are setting it again on line 97?
    
team = [chosen_pokemon]

for battle_number in range(1,4):
    if chosen_pokemon.health <= 0:

        break

    else:
        pokemon_pool = [
            Pokemon("Pikachu", 125, "Thunderbolt", 25),
            Pokemon("Squirtle", 140, "Water Jet", 10),
            Pokemon("Charmander", 90, "Flamethrower", 30)
        ]
        enemy = random.choice(pokemon_pool) # Working on this step right now, add on if you can



print(f"{chosen_pokemon.name} VS {enemy.name}! Prepare to fight!")
while chosen_pokemon.health > 0 and enemy.health > 0:
    line()
    print("-----Pokemon fight-------")
    print("1. Fight")
    print("2. Run away (Exit the game...)")
    print("3. Heal your Pokemon")
    line()
    choice1 = input("Choose to FIGHT, RUN AWAY, or HEAL: ").lower()


    # I want to make a code that makes the enemy pokemon fight back until it dies or until the chosen pokemon dies. (Or if they run away or something...)

    if (choice1 == "fight") or ( choice1 == "1"):
        chosen_pokemon.attack(enemy)
        if enemy.health == 0:
            print(f"{enemy.name} has fainted! YOU WIN! YAY!")
            break

    elif (choice1 == "run away") or (choice1 == "2"):
        print("You grab {chosen_pokemon} and run away from the fight! (Hope you had fun playing this far! or not...)")
        break

    elif (choice1 == "heal") or (choice1 == "3"):
        chosen_pokemon.heal() 

    else:
        print("Invalid Answer! Turn wasted!")

    enemy_turn(enemy, chosen_pokemon)



