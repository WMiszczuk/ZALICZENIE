import time
import random
import pygame

# OD URUCHOMIENIA GRY, 1 sec = 1000



class Kot:
    def __init__(self, name):
        self.name = name

        self.hunger = 100
        self.fun = 100
        self.love = 100
        self.company = 100


        self.is_sick = False
        self.has_poop = False

        # CZAS
        current_time = pygame.time.get_ticks()
        self.last_update_time = current_time
        self.last_sick_check = current_time
        self.last_poop_time = current_time

   #spadanie potrzeb
    def update_needs(self):
        now = pygame.time.get_ticks()
        
        # Co 1 sekunde
        if now - self.last_update_time >= 1000:
            self.hunger = max(0, self.hunger - 2)
            self.fun = max(0, self.fun - 2)
            self.love = max(0, self.love - 2)
            self.company = max(0, self.company - 2)

            self.last_update_time = now




    def check_sick(self):
        now = pygame.time.get_ticks()

        # choroba co 10s
        if now - self.last_sick_check >= 10000:
            self._check_sick()
            self.last_sick_check = now

        # kuweta co 15s
        if now - self.last_poop_time >= 15000:
            self.has_poop = True
            self.last_poop_time = now

    def feed(self, food_type):
        if self.is_sick:
            return False

        if food_type == "wet":
            self.hunger = min(100, self.hunger + 100)
        elif food_type == "dry":
            self.hunger = min(100, self.hunger + 70)
        elif food_type == "snack":
            self.hunger = min(100, self.hunger + 30)

        return True

# wszystkie potrzeby

    def play(self, amount):
        self.fun = min(100, self.fun + amount)
        self.company = min(100, self.company + amount // 2)

    def pet(self):
        self.love = min(100, self.love + 20)

    def talk(self):
        self.company = min(100, self.company + 30)

    def give_medicine(self):
        self.is_sick = False

    def clean_litter(self):
        if self.has_poop:
            self.has_poop = False
            return True
        return False


  #opadanie

    def _decrease_needs(self):
        self.hunger = max(0, self.hunger - 1)
        self.fun = max(0, self.fun - 1)
        self.love = max(0, self.love - 1)
        self.company = max(0, self.company - 1)

    def _check_sick(self):
        if self.is_sick:
            return

        bad = sum([
            self.hunger < 20,
            self.fun < 20,
            self.love < 20,
            self.company < 20
        ])

        if bad >= 2:
            chance = bad * 15
            if random.randint(1, 100) <= chance:
                self.is_sick = True


            if (
                    self.hunger < 20
                    or self.fun < 20
                    or self.love < 20
                    or self.company < 20
            ):
                chance = random.randint(1, 100)

                if chance <= 30:
                    self.is_sick = True
                    print("KOT ZACHOROWAŁ 😿")

# leczenie

    def give_medicine(self):
        if self.is_sick:
            self.is_sick = False
            print("Kot wyleczony ❤️")


    def update(self):
        self.update_needs()
        self.check_sick()
