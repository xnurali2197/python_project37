class Product:
    def __init__(self, name, price, category, brand, description):
        self.name = name
        self.price = price
        self.category = category
        self.brand = brand
        self.description = description

    def get_product_info(self):
        return {
            'name': self.name,
            'price': self.price,
            'category': self.category,
            'brand': self.brand,
            'description': self.description
        }

    def update_price(self, new_price):
        self.price = new_price

    def get_name(self):
        return self.name

    def get_price(self):
        return self.price

    def get_category(self):
        return self.category

    def get_brand(self):
        return self.brand

    def get_description(self):
        return self.description


class Order:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        self.products.remove(product)

    def get_order_total(self):
        total = 0
        for product in self.products:
            total += product.get_price()
        return total


class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.orders = []

    def place_order(self, order):
        self.orders.append(order)

    def get_order_history(self):
        return self.orders


class ECommerceSystem:
    def __init__(self):
        self.products = []
        self.customers = []
        self.orders = []

    def add_product(self, product):
        self.products.append(product)

    def add_customer(self, customer):
        self.customers.append(customer)

    def get_all_products(self):
        return self.products

    def get_all_customers(self):
        return self.customers

    def get_all_orders(self):
        return self.orders


product1 = Product('Laptop', 1000, 'Electronics', 'Apple', 'MacBook Air')
product2 = Product('Smartphone', 500, 'Electronics', 'Samsung', 'Galaxy S22')
product3 = Product('TV', 800, 'Electronics', 'Sony', '4K TV')

order = Order()
order.add_product(product1)
order.add_product(product2)

customer = Customer('John', 'john@example.com')
customer.place_order(order)

ecommerce_system = ECommerceSystem()
ecommerce_system.add_product(product1)
ecommerce_system.add_product(product2)
ecommerce_system.add_product(product3)
ecommerce_system.add_customer(customer)
ecommerce_system.orders.append(order)

print(ecommerce_system.get_all_products()[0].get_name())
print(ecommerce_system.get_all_products()[1].get_price())
print(ecommerce_system.get_all_customers()[0].get_order_history()[0].get_order_total())