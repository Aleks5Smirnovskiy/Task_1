import pytest

from bun import Bun


@pytest.mark.parametrize(
    "name, price",
    [
        ("black bun", 100),
        ("white bun", 199.99),
        ("red bun", 0),
    ],
)
def test_bun_getters_return_constructor_values(name, price):
    bun = Bun(name, price)

    assert bun.get_name() == name
    assert bun.get_price() == price