from math import ceil
class Solution:

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
       
        r = max(piles)
        l=1
        mn =r
        def valid(k):
            h1 = h
            for i in range(len(piles)):
                h1-=ceil(piles[i]/k)
                if h1<0:
                    return False
            return True



        while l<=r:
            m = int((l+r)/2)
            if valid(m):
                mn = min(mn,m)
                r=m-1
            else:
                l=m+1
        return mn


        