import random
from core.player import Player
class Game:
    def start(self):
        choose = int(input("enter your chioce. 1|2"))
        if choose == 1:
            self.create_player()
        else:
            print("bey")

    def show_menu(self):
        print("hello! 1: start game \n 2: exite")


    def create_player(self):
        self.player = Player()
        return self.player


    def monster_random_choose(self):
        pass


    def battle(self, player, monster):
        player_turn = False
        monster_turn = False

        monster_roll = self.roll_dice(6) + monster.speed
        player_roll = self.roll_dice(6) + player.speed
        if player_roll >= monster_roll:
            player.attack(monster)
            monster_turn = True
        else:
            monster.attack(player)
            player_turn = True
        while player.hp > 0 and monster.hp > 0:
            monster_roll = self.roll_dice(20) + monster.speed
            player_roll = self.roll_dice(20) + player.speed
            if player_roll >= monster_roll:
                player.attack(monster)
                player_turn = False
                monster_turn = True
            else:
                monster.attack(player)
                player_turn = True
                monster_turn = False


        



    def roll_dice(sides):
        return random.randint(1, sides)
    

