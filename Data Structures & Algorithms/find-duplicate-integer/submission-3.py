class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow= 0
        fast = 0
        while fast!=slow or (slow ==0 and fast==0):
            fast = nums[nums[fast]]
            slow=nums[slow]
        slow1 =0
        while nums[slow1]!=nums[slow]:
            slow= nums[slow]
            slow1=nums[slow1]
        return nums[slow]