from project.products.base_product import BaseProduct
from project.products.chair import Chair
from project.products.hobby_horse import HobbyHorse
from project.stores.base_store import BaseStore
from project.stores.furniture_store import FurnitureStore
from project.stores.toy_store import ToyStore


class FactoryManager:
    def __init__(self, name: str):
        self.name = name
        self.income: float = 0.0
        self.products: list[BaseProduct] = []
        self.stores: list[BaseStore] = []

    def produce_item(self, product_type: str, model: str, price: float):
        product_class = {"Chair": Chair, "HobbyHorse": HobbyHorse}.get(product_type)

        if product_class is None:
            raise Exception("Invalid product type!" )

        product = product_class(model, price)
        self.products.append(product)
        return f"A product of sub-type {product.sub_type} was produced."


    def register_new_store(self, store_type: str, name: str, location: str):
        store_class = {"FurnitureStore": FurnitureStore, "ToyStore": ToyStore}.get(store_type)

        if store_class is None:
            raise Exception(f"{store_type} is an invalid type of store!")

        store = store_class(name, location)
        self.stores.append(store)
        return f"A new {store_type} was successfully registered."

    def sell_products_to_store(self, store: BaseStore, *products: BaseProduct):
        if store.capacity < len(products):
            return f"Store {store.name} has no capacity for this purchase."

        filtered_products = [p for p in products if p.sub_type.lower() in store.store_type.lower()]

        if not filtered_products:
            return "Products do not match in type. Nothing sold."

        for product in filtered_products:
            store.products.append(product)
            self.products.remove(product)
            store.capacity -= 1
            self.income += product.price

        return f"Store {store.name} successfully purchased {len(filtered_products)} items."

    def unregister_store(self, store_name: str):
        store = None
        for s in self.stores:
            if s.name == store_name:
                store = s
                break

        if store is None:
            raise Exception("No such store!")

        if store.products:
            return "The store is still having products in stock! Unregistering is inadvisable."

        self.stores.remove(store)
        return f"Successfully unregistered store {store.name}, location: {store.location}."

    def discount_products(self, product_model: str):
        discounted_count = 0
        for p in self.products:
            if p.model == product_model:
                p.discount()
                discounted_count += 1

        return f"Discount applied to {discounted_count} products with model: {product_model}"

    def request_store_stats(self, store_name: str) :
        store = None
        for s in self.stores:
            if s.name == store_name:
                store = s
                break

        if store is None:
            return "There is no store registered under this name!"

        return store.store_stats()

    def statistics(self) -> str:
        total_net_price = sum(product.price for product in self.products)

        model_counts = {}
        for product in self.products:
            if product.model not in model_counts:
                model_counts[product.model] = 0
            model_counts[product.model] += 1

        lines = [
            f"Factory: {self.name}",
            f"Income: {self.income:.2f}",
            "***Products Statistics***",
            f"Unsold Products: {len(self.products)}. Total net price: {total_net_price:.2f}",
        ]

        for model in sorted(model_counts.keys()):
            lines.append(f"{model}: {model_counts[model]}")

        lines.append(f"***Partner Stores: {len(self.stores)}***")
        for store_name in sorted(store.name for store in self.stores):
            lines.append(store_name)

        return "\n".join(lines)


