class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i,j=0,0
        l1,l2=len(word1),len(word2)
        res = ""
        while i<l1 and j <l2:
            res+=word1[i]
            res+=word2[j]
            i+=1
            j+=1
        
        if i>=l1:
            for c in word2[j:]:
                res+=c
        else:
            for c in word1[i:]:
                res+=c
        return res