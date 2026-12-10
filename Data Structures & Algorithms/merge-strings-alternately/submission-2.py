class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i=0
        l1,l2=len(word1),len(word2)
        bottleneck = min(l1,l2)
        res = ""
        while i < bottleneck:
            res+=word1[i]
            res+=word2[i]
            i+=1
        
        if i>=l1:
            for c in word2[i:]:
                res+=c
        elif i>=l2:
            for c in word1[i:]:
                res+=c
        return res