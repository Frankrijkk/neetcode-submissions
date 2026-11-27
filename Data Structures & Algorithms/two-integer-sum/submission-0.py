class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seenmap = {}
        for i in range(len(nums)):
            if seenmap.get(nums[i]) != None:
                return [seenmap[nums[i]],i]

            jt = target - nums[i]
            seenmap[jt]=i
