from bun import Bun
import random

bun_names = ['Кунжутная', 'С сыром', 'Вкусная', 'Классическая', 'Сладкая',]


def random_bun_name_and_price():
    name = random.choice(bun_names)
    price = random.randint(1,100) + random.random()
    create_bun = Bun(name, price)
    return name, price, create_bun


def random_bun():
    name, price, create_bun = random_bun_name_and_price()
    return create_bun