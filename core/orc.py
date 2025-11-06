import random

class Orc:
    def __init__(self, name, speed, power, armor_rating, weapon, hp = 50,  type = "orc" ):
        self.name = name
        self.speed = speed
        self. power = power
        self.armor_rating = armor_rating
        self.weapon = weapon
        self.type = type
        self.hp = hp

    
    def speak(self):
        print(f"{self.name}")


    def attack(self, player):
        player.hp -= self.power
     


    def initialization_speed(self):
        self.spped = random.randint(0, 5)


    def initialization_power(self):
        self.power = random.randint(10 ,15)


    def initialization_armor_rating(self):
        self.armor_rating = random.randint(2, 8)


    def randomal_weapon(self):
        weapons_list = ["חרב", "גרזן", "סכין"]
        self.weapon = random.choice(weapons_list)

    












































# if __name__ == "__main__":
#     f = Orc("deded", 4, 4, 5, "gjgjg")
# f.speak()