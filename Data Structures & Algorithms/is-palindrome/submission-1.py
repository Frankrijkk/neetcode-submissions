class Solution:
    def isPalindrome(self, s: str) -> bool:
        ls = list(s.lower())
        i,j = 0,len(s)-1
        while i<j:
            if ls[i] not in "abcdefghijklmnopqrstuwvxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890":
                i+=1
                continue
            if ls[j] not in "abcdefghijklmnopqrstuwvxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890":
                j-=1
                continue    
            if ls[i]!=ls[j]:
                print(i,j)
                return False
            i+=1
            j-=1
        return True
