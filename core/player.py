import random
class Player:
    def __init__(self, name: str, speed: int, power: int, armor_rating: int, profession):
        self.name = name
        self.speed = speed
        self.power = power
        self.armor_rating = armor_rating
        self.profession = profession
        self.hp = 50


    def speak(self):
        print(f"{self.name}")
        
    
    def attack(self, monster):
        monster.hp -= self.power


    def helthe(self):
        if self.profession == "Healer":
            self.hp += 10


    def initialization_speed(self):
        self.speed = random.randint(5, 10)


    def initialization_power(self):
        number = random.randint(5, 10)
        self.profession = number
        if self.profession == "worier":
            self.profession += 2


    def initialization_armor(self):
        self.armor_rating = random.randint(5, 15)