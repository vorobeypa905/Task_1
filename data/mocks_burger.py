from unittest.mock import Mock


bun_price = 10.0
ingridient_price = 130.0
sauce_price = 20.0

bun_name = "Кунжутная"
ingridient_name = "Котлета"
sauce_name = "Чесночный"

ingridient_type_filling = "FILLING"
ingridient_type_sauce = "SAUCE"

def create_mock_bun():
    mock_bun = Mock()
    mock_bun.get_name.return_value = bun_name
    mock_bun.get_price.return_value = bun_price
    return mock_bun


def create_mock_ingredient():
    mock_ingredient = Mock()
    mock_ingredient.get_type.return_value = ingridient_type_filling
    mock_ingredient.get_name.return_value = ingridient_name
    mock_ingredient.get_price.return_value = ingridient_price
    return mock_ingredient


def create_mock_sauce():
    mock_sauce = Mock()
    mock_sauce.get_type.return_value = ingridient_type_sauce
    mock_sauce.get_name.return_value = sauce_name
    mock_sauce.get_price.return_value = sauce_price
    return mock_sauce

