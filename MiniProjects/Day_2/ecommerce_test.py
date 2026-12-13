
import pytest

from ecommerce import EcommerceSystem


@pytest.fixture
def store():
    system = EcommerceSystem()

    system.create_product("P101", "Laptop", 50000, 10)
    system.create_product("P102", "Mouse", 500, 5)
    system.create_product("P103", "Keyboard", 1000, 0)

    return system


def test_create_product(store):
    assert store.get_product("P101").stock == 10


def test_successful_purchase(store):
    store.purchase_product("P101", 3)

    print(store.get_product("P101"))

    assert store.get_product("P101").stock == 7


def test_purchase_exact_available_stock(store):
    store.purchase_product("P102", 5)

    assert store.get_product("P102").stock == 0


def test_purchase_more_than_available_stock(store):
    with pytest.raises(ValueError):
        store.purchase_product("P101", 11)

    assert store.get_product("P101").stock == 10


def test_purchase_out_of_stock_product(store):
    with pytest.raises(ValueError):
        store.purchase_product("P103", 1)

    assert store.get_product("P103").stock == 0


def test_purchase_nonexistent_product(store):
    with pytest.raises(ValueError):
        store.purchase_product("P999", 1)


@pytest.mark.parametrize("quantity", [0, -1, -10])
def test_invalid_purchase_quantity(store, quantity):
    with pytest.raises(ValueError):
        store.purchase_product("P101", quantity)

    assert store.get_product("P101").stock == 10


def test_duplicate_product_id(store):
    with pytest.raises(ValueError):
        store.create_product("P101", "Another Laptop", 60000, 5)


def test_invalid_product_price(store):
    with pytest.raises(ValueError):
        store.create_product("P104", "Monitor", -100, 5)


def test_invalid_initial_stock(store):
    with pytest.raises(ValueError):
        store.create_product("P105", "Monitor", 20000, -5)
