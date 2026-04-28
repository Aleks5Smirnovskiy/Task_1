import pytest

from database import Database
from ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


@pytest.mark.parametrize(
    "method_name, expected_count",
    [
        ("available_buns", 3),
        ("available_ingredients", 6),
    ],
)
def test_database_contains_expected_number_of_items(method_name, expected_count):
    database = Database()

    items = getattr(database, method_name)()

    assert len(items) == expected_count


def test_database_available_buns_have_expected_values():
    database = Database()

    buns = database.available_buns()
    actual = [(bun.get_name(), bun.get_price()) for bun in buns]

    assert actual == [
        ("black bun", 100),
        ("white bun", 200),
        ("red bun", 300),
    ]


def test_database_available_ingredients_have_expected_values():
    database = Database()

    ingredients = database.available_ingredients()
    actual = [
        (ingredient.get_type(), ingredient.get_name(), ingredient.get_price())
        for ingredient in ingredients
    ]

    assert actual == [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
        (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
        (INGREDIENT_TYPE_FILLING, "cutlet", 100),
        (INGREDIENT_TYPE_FILLING, "dinosaur", 200),
        (INGREDIENT_TYPE_FILLING, "sausage", 300),
    ]