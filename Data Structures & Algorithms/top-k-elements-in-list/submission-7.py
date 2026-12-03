class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        for n in nums:
            if n in freq:
                freq[n]+=1
            else:
                freq[n]=1
        countToN = [[]]*(len(nums)+1)
        for a,b in freq.items():
            if countToN[b]:
                countToN[b].append(a)
            else:
                countToN[b]= [a]

        res=[]
        for i in range(len(countToN)-1,0,-1):
            if countToN[i]:
                for n in countToN[i]:
                    res.append(n)
                    if len(res)==k:
                        return res