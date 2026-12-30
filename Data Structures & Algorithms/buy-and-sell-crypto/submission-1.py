class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        p = prices
        maxp = 0
        l,r = 0,1
        while r<len(prices):
            if p[l] < p[r]:
                profit = p[r] - p[l]
                maxp = max(maxp, profit)
            else:
                l=r
            r+=1
        return maxp




        
            
        
      







            
            



            




        