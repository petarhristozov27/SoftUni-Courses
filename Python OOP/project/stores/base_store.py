from abc import ABC, abstractmethod

from project.products.base_product import BaseProduct


class BaseStore(ABC):
    def __init__(self, name: str, location: str, capacity: int):
        self.name = name
        self.location = location
        self.capacity = capacity
        self.products: list[BaseProduct] = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value == "" or value.isspace() == True:
            raise ValueError("Store name cannot be empty!")
        self._name = value

    @property
    def location(self):
        return self._location

    @location.setter
    def location(self, value):
        if len(value.strip()) != 3:
            raise ValueError("Store location must be 3 chars long!")
        self._location = value

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        if value < 0:
            raise ValueError("Store capacity must be a positive number or 0!")
        self._capacity = value

    def get_estimated_profit(self):
        total_price = sum(p.price for p in self.products)
        profit = 0.1 * total_price
        return f"Estimated future profit for {len(self.products)} products is {profit:.2f}"

    @property
    @abstractmethod
    def store_type(self):
        pass

    @property
    @abstractmethod
    def get_type(self):
        pass

    def store_stats(self):
        products_summary = {}
        for product in self.products:
            if product.model not in products_summary:
                products_summary[product.model] = {"count": 0, "total_price": 0}
            products_summary[product.model]["count"] += 1
            products_summary[product.model]["total_price"] += product.price

        stats = [
            f"Store: {self.name}, location: {self.location}, available capacity: {self.capacity}",
            self.get_estimated_profit(),
            self.get_type
        ]

        for model in sorted(products_summary.keys()):
            count = products_summary[model]["count"]
            average_price = products_summary[model]["total_price"] / count
            stats.append(f"{model}: {count}pcs, average price: {average_price:.2f}")

        return "\n".join(stats)