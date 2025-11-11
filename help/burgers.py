from help.buns import random_bun
from help.ingridients import create_sauce, create_filling

from burger import Burger

def create_buns_only_burger():
    burger = Burger()
    buns = random_bun()
    burger.set_buns(buns)
    return burger

def create_base_burger():
    burger = Burger()
    buns = random_bun()
    burger.set_buns(buns)
    burger.add_ingredient(create_filling())
    burger.add_ingredient(create_sauce())
    return burger
