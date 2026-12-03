class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod=1
        zeroSpotted=False
        twoZeroes=False
        for n in nums:
            if n !=0:
                prod*=n
            else:
                if zeroSpotted:
                    twoZeroes=True
                zeroSpotted=True
            
        if twoZeroes:
            return [0]* len(nums)
        res=[]
        for i in range(len(nums)):
            if nums[i]==0 :
                res.append(prod)
            elif zeroSpotted:
                res.append(0)
            else:
                res.append(int(prod/nums[i]))
        return res