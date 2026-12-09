class Solution:

    def trap(self, height: List[int]) -> int:
        l,r = 0, len(height)-1
        maxl,maxr= height[l],height[r]
        res=0
        
        while l<r:
            if maxl<=maxr:
                l+=1
                maxl= max(maxl,height[l])
                
                bottleneck = min(maxr,maxl)
                if bottleneck>height[l]:
                    res+=bottleneck-height[l]
            else:
                r-=1

                maxr=max(maxr,height[r])
                
                bottleneck = min(maxr,maxl)
                if bottleneck>height[r]:
                    res+=bottleneck-height[r]
            


                
        return res
                