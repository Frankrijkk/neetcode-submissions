class Solution:
    def validPalindrome(self, s: str) -> bool:
        if len(s)==0 or len(s)==1:
            return True
        l,r=0,len(s)-1
        while l<r:
            if s[l]!=s[r]:
                out1 = True
                out2=True
                l1= l
                r1 = r-1
                while l1<r1:
                    if s[l1]!=s[r1]:
                        out1= False
                    l1+=1
                    r1-=1
                l+=1
                while l<r:
                    if s[l]!=s[r]:
                        out2= False
                    l+=1
                    r-=1
                return out1 or out2
            else:
                l+=1
                r-=1
        return True
