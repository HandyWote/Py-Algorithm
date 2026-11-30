class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n: int = n
        self.discount: int = discount
        self.product_list: dict[int, int] = {product: price for product, price in zip(products, prices)}
        self.customer_nums: int = 0

    def getBill(self, products: list[int], amounts: list[int]) -> float:
        bill: float = 0.0
        self.customer_nums += 1
        for product, amount in zip(products, amounts):
            bill += self.product_list.get(product, 0) * amount
        if self.customer_nums != 0 and self.customer_nums % self.n == 0:
            return bill * (100 - self.discount) / 100
        return bill

