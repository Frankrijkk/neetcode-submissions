class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums)==2:
            return min(nums)
        if len(nums)==1:
            return nums[0]

        mn = first= nums[0]
        
        l,r = 0,len(nums)-1
        while l<=r:
            m = (l+r)//2
            if nums[m]>mn:
                l=m+1
            else:
                mn = nums[m]
                r = m-1
        return mn