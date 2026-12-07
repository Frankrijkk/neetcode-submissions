class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        mx=0
        for num in s:
            if num-1 in s:
                continue
            else:
                last=num
                n=1
                found = False
                while last + 1 in s:
                    n+=1
                    last+=1
                if mx<n:
                    mx=n  
                    

   

        return mx
                    