class Solution:
    def minWindow(self, s: str, t: str) -> str:
        counts = {}
        have={}
        for c in t:
            counts[c]= 1 + counts[c] if c in counts else 1
            have[c]=0
        need = sum(counts.values())
        mn = ""
        l,r= 0,0
        
        while l<=r and r<=len(s):
            # print(l,r,s[l:r])
            # print(need,have)
            if need ==0:
                if mn=="" or len(mn)> r-l:
                    mn=s[l:r]
                # print("new mn:",mn)
                if s[l] in counts:
                    have[s[l]]-=1
                    # print(counts,have)
                    if counts[s[l]] - have[s[l]] >0:
                        need+=1
                l+=1
                
            else:
               
                if r< len(s) and s[r] in counts:
                    if counts[s[r]] - have[s[r]]>0:
                        need-=1
                    
                    have[s[r]]+=1
                r+=1
            
        return mn