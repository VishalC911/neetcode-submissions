class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 7,1,5,3,6,4
        # l r
        mp = 0
        l = 0
        for r in range(len(prices)):
            cp = prices[r] - prices[l]
            mp = max(mp, cp)
            if prices[r] < prices[l]:
                l = r
        return mp
            

        