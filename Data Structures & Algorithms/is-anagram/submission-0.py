class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = {a:0 for a in "abcdefghijklmnopqrstuvwxyz"}
        for l in s:
            letters[l]+=1
        for l in t:
            letters[l]-=1
        for record in letters.values():
            if record!=0:
                return False
        return True
        
