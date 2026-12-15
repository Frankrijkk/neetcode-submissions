class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums)==1:
            return 0 if nums[0] == target else -1
        elif len(nums)==2:
            return 0 if nums[0] == target else 1 if nums[1]==target else -1
        mn = 0
        l,r= 0,len(nums)-1
        if target<nums[0]:
            right=True
        elif target > nums[0]:
            right = False
        else:
            return 0
        while l<=r:
            m= (l+r)//2
            # print(m,nums,target,right)
            if nums[m]==target:
                return m
            else:
                if nums[m]>=nums[0]: # if nums[m]>nums[0] then this case: 3 4 5 6 1 2
                    if right:
                        l = m+1
                    else:
                        if nums[m]>target:
                            r = m-1
                        else:
                            l = m+1 
                else: # this case  6 7 1 2 3 4 5
                    if not right:
                        r= m-1
                    else:
                        if nums[m]>target:
                            r = m-1
                        else:
                            l=m+1
            # print("new l r",l,r)
        return -1
            
            
   