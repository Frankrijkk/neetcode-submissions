class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l,r=0,0
        c1 = {}
        for v in s1:
            c1[v] = 1+ c1[v] if v in c1 else 1
        #print(c1,"sdads")
        c2  = {}
        
        while r<len(s2):
            #print("beg",c2,l,r)
            c2[s2[r]] = 1 + c2[s2[r]] if s2[r] in c2 else 1
            if r-l>=len(s1):    
                c2[s2[l]]-=1
                l+=1
            equal = True
            
            for p in c1:
                if  p not in c2 or c1[p] != c2[p]:
                    equal = False
                    break
            if equal:
                return True
            
            #print("end",c2)
            
            r+=1
        

        return False            
