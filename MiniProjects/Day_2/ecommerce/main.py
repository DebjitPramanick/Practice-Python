'''
Build a basic e-commerce system where admin can create products in inventory, customers 
can purchase them. Keep it simple. Inventory count should be updated after each action.

Test case is in ecommerce_test.py
'''

from .product import Product
from .inventory import Inventory
from .user import User

class EcommerceSystem:
    def __init__(self):
        self.inventory = Inventory()
        self.admin = User(name="Alex", role="admin")
        self.products: list[Product] = []
        self.product_codes = {}

    def create_product(self, code, name, price, stock):
        if code in self.product_codes:
            raise ValueError("Duplicate product code.")
        
        if price < 0 or stock < 0:
            raise ValueError("Invalid price or stock")

        new_product = Product(code=code, name=name, price=price, stock=stock, inventory_id=self.inventory.id)
        self.products.append(new_product)
        self.product_codes[code] = True

    def get_product(self, code):
        if code == None:
            raise ValueError("No product code is passed.")

        product = next(
            (item for item in self.products if item.code == code),
            None
        )

        if product == None:
            raise ValueError("No product found.")

        return product

    def purchase_product(self, code, quantity):
        if quantity <= 0:
            raise ValueError("Wrong quantity.")

        product = self.get_product(code)

        if quantity > product.stock:
            raise ValueError("Stock is not available.")

        product.stock -= quantity

    def update_stock(self, code, quantity):
        if quantity < 0:
            raise ValueError("Wrong quantity.")

        product = self.get_product(code)

        product.stock = quantity

    def delete_product(self, code):
        updated_products = [item for item in self.products if item.code != code]
        self.products = updated_products
        del self.product_codes[code]

    def get_inventory(self):
        return [item for item in self.products if item.inventory_id != self.inventory.id]


