class Solution:
    def trap(self, height: List[int]) -> int:
        maxl,maxr = 0,0
        l,r = 0, len(height)-1
        sm = 0
        while l<r:
            maxl = max(maxl,height[l])
            maxr = max(maxr,height[r])
            if maxl<=maxr:
                l+=1
                curr = min(maxl,maxr) - height[l]
                
                if curr>0:
                    sm+=curr
            else:
                r-=1
                curr = min(maxl,maxr) - height[r]
                if curr>0:
                    sm+=curr
        return sm