class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        p = 0
        d = 0
        for i in range(len(nums)):
            if nums[i]==val:
                d+=1
            if i+p<len(nums):
                nums[i]=nums[i+p]
            print(nums,p,i)
            
            
            while nums[i]==val and i+p<len(nums)-1:
                p+=1
                nums[i]=nums[i+p]
            
                

        return len(nums)-d