class Solution:
    def validPalindrome(self, s: str) -> bool:
        if len(s)==0 or len(s)==1:
            return True
        def isPal(i, j):
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            return True
        l,r = 0,len(s)-1
        while l<r:
            if s[l]!=s[r]:
                return isPal(l+1,r) or isPal(l,r-1)
            else:
                l+=1
                r-=1
        return True