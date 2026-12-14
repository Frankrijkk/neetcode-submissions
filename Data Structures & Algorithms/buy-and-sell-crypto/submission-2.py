class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0,1
        mx=0
        minl = float("inf")
        while r<len(prices):
            minl = min(minl,prices[l])
            mx = max(mx,prices[r]-minl)
            
            r+=1
            l+=1
        return mx