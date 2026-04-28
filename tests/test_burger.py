from unittest.mock import Mock

import pytest

from burger import Burger


def test_set_buns_sets_bun_object():
    burger = Burger()
    bun = Mock()

    burger.set_buns(bun)

    assert burger.bun is bun


def test_add_and_remove_ingredient_change_ingredients_list():
    burger = Burger()
    ingredient_1 = Mock()
    ingredient_2 = Mock()

    burger.add_ingredient(ingredient_1)
    burger.add_ingredient(ingredient_2)
    burger.remove_ingredient(0)

    assert burger.ingredients == [ingredient_2]


@pytest.mark.parametrize(
    "index,new_index,expected_order",
    [
        (0, 2, ["second", "third", "first"]),
        (2, 0, ["third", "first", "second"]),
    ],
)
def test_move_ingredient_changes_position(index, new_index, expected_order):
    burger = Burger()
    ingredients = [Mock(name="first"), Mock(name="second"), Mock(name="third")]
    burger.ingredients = ingredients.copy()

    burger.move_ingredient(index, new_index)

    actual_order = [ingredient._extract_mock_name() for ingredient in burger.ingredients]
    assert actual_order == expected_order


def test_get_price_sums_double_bun_and_ingredients_prices():
    burger = Burger()
    bun = Mock()
    ingredient_1 = Mock()
    ingredient_2 = Mock()

    bun.get_price.return_value = 100
    ingredient_1.get_price.return_value = 25
    ingredient_2.get_price.return_value = 50

    burger.set_buns(bun)
    burger.add_ingredient(ingredient_1)
    burger.add_ingredient(ingredient_2)

    assert burger.get_price() == 275


def test_get_receipt_returns_expected_string():
    burger = Burger()
    bun = Mock()
    ingredient = Mock()

    bun.get_name.return_value = "sesame bun"
    bun.get_price.return_value = 50

    ingredient.get_type.return_value = "SAUCE"
    ingredient.get_name.return_value = "ketchup"
    ingredient.get_price.return_value = 10

    burger.set_buns(bun)
    burger.add_ingredient(ingredient)

    expected_receipt = (
        "(==== sesame bun ====)\n"
        "= sauce ketchup =\n"
        "(==== sesame bun ====)\n"
        "\n"
        "Price: 110"
    )

    assert burger.get_receipt() == expected_receipt