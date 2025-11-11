import pytest
from burger import Burger
from data.mocks_burger import (
    create_mock_bun,
    create_mock_ingredient,
    create_mock_sauce,
    bun_price,
    ingridient_price,
    sauce_price,
    bun_name,
    ingridient_name,
    sauce_name,
    ingridient_type_filling,
    ingridient_type_sauce )


class TestBurger:

    def test_set_buns(self):
        burger = Burger()
        mock_bun = create_mock_bun()
        burger.set_buns(mock_bun)

        assert burger.bun == mock_bun
        assert burger.bun.get_name() == bun_name
        assert burger.bun.get_price() == bun_price

    def test_add_ingredient(self):
        burger = Burger()
        mock_bun = create_mock_bun()
        mock_ingredient = create_mock_ingredient()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient
        assert burger.ingredients[0].get_name() == ingridient_name
        assert burger.ingredients[0].get_price() == ingridient_price

    def test_remove_ingredient(self):
        burger = Burger()
        mock_bun = create_mock_bun()
        mock_ingredient1 = create_mock_ingredient()
        mock_ingredient2 = create_mock_sauce()
        mock_ingredient3 = create_mock_ingredient()

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.add_ingredient(mock_ingredient3)

        # Убеждаемся, что изначально 3 ингредиента
        assert len(burger.ingredients) == 3

        # Удаляем ингредиент по индексу 1 (второй в списке)
        burger.remove_ingredient(1)

        # Проверяем что осталось 2 ингредиента
        assert len(burger.ingredients) == 2
        # Проверяем что удалился правильный ингредиент
        assert burger.ingredients[0] == mock_ingredient1
        assert burger.ingredients[1] == mock_ingredient3
        # Проверяем что mock_ingredient2 удален
        assert mock_ingredient2 not in burger.ingredients

    def test_move_ingredient(self):
        burger = Burger()
        mock_bun = create_mock_bun()
        mock_ingredient1 = create_mock_ingredient()
        mock_ingredient2 = create_mock_sauce()
        mock_ingredient3 = create_mock_ingredient()

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.add_ingredient(mock_ingredient3)

        burger.move_ingredient(0, 2)

        assert len(burger.ingredients) == 3
        assert burger.ingredients[0] == mock_ingredient2
        assert burger.ingredients[1] == mock_ingredient3
        assert burger.ingredients[2] == mock_ingredient1

    def test_get_price_calculation(self):
        burger = Burger()
        mock_bun = create_mock_bun()
        mock_ingredient1 = create_mock_ingredient()
        mock_ingredient2 = create_mock_sauce()

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)

        price = burger.get_price()

        expected_price = (bun_price * 2) + ingridient_price + sauce_price
        assert price == expected_price

    def test_get_receipt_content(self):
        """Тест корректного содержания чека"""
        burger = Burger()

        mock_bun = create_mock_bun()
        mock_ingredient1 = create_mock_ingredient()
        mock_ingredient2 = create_mock_sauce()

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)

        receipt = burger.get_receipt()

        expected_price = (bun_price * 2) + ingridient_price + sauce_price

        expected_lines = [
            f"(==== {bun_name} ====)",
            f"= {ingridient_type_filling.lower()} {ingridient_name} =",
            f"= {ingridient_type_sauce.lower()} {sauce_name} =",
            f"(==== {bun_name} ====)",
            "",
            f"Price: {expected_price}"
        ]
        expected_receipt = "\n".join(expected_lines)
        assert receipt == expected_receipt

