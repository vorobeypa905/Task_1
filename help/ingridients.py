import random
from ingredient import Ingredient
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

sauce_name = ['Сырный', 'Барбекю', 'Горчичный', 'Кисло-сладкий',  'Чесночный']
filling_name =['Котлета', 'Огурец', 'Сыр', 'Помидор', 'Капуста']


def create_filling() -> Ingredient:
    name = random.choice(filling_name)
    price = round(random.uniform(100, 200), 2)
    return Ingredient(
        ingredient_type=INGREDIENT_TYPE_FILLING,
        name=name,
        price=price
    )


def create_sauce() -> Ingredient:
    name = random.choice(sauce_name)
    price = round(random.uniform(10, 100), 2)
    return Ingredient(
        ingredient_type=INGREDIENT_TYPE_SAUCE,
        name=name,
        price=price
    )


def create_random_ingredient() -> Ingredient:
    return random.choice([create_sauce, create_filling])()

def random_ingredient(return_with = ''):

    ingredient = create_random_ingredient()

    if return_with == 'PRICE':
        return ingredient.price, ingredient
    elif return_with == 'NAME':
        return ingredient.name, ingredient
    elif return_with == 'TYPE':
        return ingredient.type, ingredient
    elif return_with == 'ALL':
        return ingredient.name, ingredient.price,  ingredient.type, ingredient
    else:
        return ingredient