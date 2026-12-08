class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        print(nums)
        for i in range(len(nums)-2):
            if i>0:
                if nums[i]==nums[i-1]:
                    continue
            j,k=i+1,len(nums)-1
            while j<k:
                sm = nums[i]+nums[j]+nums[k]
                if sm ==0:
                    if [nums[i],nums[j],nums[k]] not in res:
                        print(nums[i],nums[j],nums[k],sm,"    ",i,j,k,res)
                        res.append([nums[i],nums[j],nums[k]])
                    j+=1
                elif sm>0:
                    k-=1
                else:
                    j+=1

        return res
                