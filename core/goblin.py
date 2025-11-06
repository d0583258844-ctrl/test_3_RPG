import random

class Goblin:
    def __init__(self,  name, speed, power, weapon, armor_rating = 1, hp = 20,  type = "goblin"):
        self.name = name
        self.speed = speed
        self.power = power
        self.armor_rating = armor_rating
        self.weapon = weapon
        self.hp = hp
        self.type = type


    def speak(self):
        print(f"{self.name} ")
        
    
    def attack(self, player):
        player.hp -= self.power


    def run_away(self):
        pass


    def initialization_speed(self):
        self.spped = random.randint(5, 10)


    def initialization_power(self):
        self.power = random.randint(5, 10)



    def randomal_weapon(self):
        weapons_list = ["חרב", "גרזן", "סכין"]
        self.weapon = random.choice(weapons_list)