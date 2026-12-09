class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minindexbuy=0
        maxprof = 0
        for i in range(len(prices)):
            if prices[i]<prices[minindexbuy]:
                minindexbuy=i
                #print (minindexbuy)
            if prices[i]- prices[minindexbuy] > maxprof:
                #print(i,minindexbuy,maxprof,prices[i]- prices[minindexbuy])
                maxprof =  prices[i]- prices[minindexbuy] 
        return maxprof