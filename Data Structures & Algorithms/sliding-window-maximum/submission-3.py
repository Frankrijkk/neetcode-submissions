class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        currmax = nums[0]
        l,r =0,0
        mxes = []
        for i in range(k):
            currmax = max(currmax,nums[r])
            r+=1
        while r<=len(nums):
            mxes.append(currmax)
            if l< len(nums)-1 and nums[l]== currmax:
                currmax = nums[l+1]
                for i in range(l+1,r):
                    currmax = max(currmax,nums[i])
            if r<len(nums):
                currmax = max(currmax,nums[r])
            r+=1
            l+=1
        return mxes