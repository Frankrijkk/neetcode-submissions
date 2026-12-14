class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l,r = 0,0
        mx =0
        counts = {a:0 for a in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}
        while r<len(s):
            counts[s[r]]+=1
            r+=1
            
            while r-l-max(counts.values())>k:
                mx = max(r-l-1,mx)
                counts[s[l]]-=1
                l+=1
        mx = max(r-l,mx)
        return mx 

        
                
        
