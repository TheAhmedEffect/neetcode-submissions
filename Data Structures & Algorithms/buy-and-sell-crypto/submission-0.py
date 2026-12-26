class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        m=prices[0]
        p=0
        for price in prices:
            m=min(m,price)
            p=max(p,price-m)
        return p