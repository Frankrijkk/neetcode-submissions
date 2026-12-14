
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tcounts ={}
        windowcounts={}
        mn =""
        for p in t:
            tcounts[p] = 1 + tcounts[p] if p in tcounts else 1   
            windowcounts[p]=0         
        l = r= 0

        formed =0 
        need = len(tcounts)
       
        while r<=len(s):
            
            

            valid = formed == need
            if valid:
                
            
                if mn=="" or  r-l<len(mn):
                    mn = s[l:r]
                if s[l] in windowcounts:
                    if windowcounts[s[l]] == tcounts[s[l]]:
                        formed -= 1
                    windowcounts[s[l]] -= 1
                l+=1
            else:
                if r<len(s) and s[r] in windowcounts:
                    windowcounts[s[r]]+=1
                
                    if windowcounts[s[r]] == tcounts[s[r]]:
                        formed += 1
                r+=1
                
        return mn
            
            