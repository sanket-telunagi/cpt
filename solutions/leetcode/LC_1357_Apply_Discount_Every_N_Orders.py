# Solution for 1357. Apply Discount Every n Orders
# Platform: LeetCode
# Date: 2026-11-30
#
class Cashier:
    
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.customer = 0
        self.mp = {}
        for i in range(len(products)) :
            self.mp[products[i]] = prices[i]
        # for product, price in zip(products,prices) :
        #     self.mp[product] = price
        self.n = n
        self.discount = discount
        


    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer += 1
        res = 0
        # for p, a in zip(product, amount) :
        #     res += a * self.mp[p]

        for i in range(len(product)) :
            res += amount[i] * self.mp[product[i]]

        if self.customer % self.n == 0 :
            res = res * ((100 - self.discount) / 100)
        
        return res 


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
