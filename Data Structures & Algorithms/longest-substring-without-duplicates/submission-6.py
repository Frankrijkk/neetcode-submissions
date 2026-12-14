class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
       
        l,r = 0,0
        window = set()
        mx = 0
        while r<len(s):
            if s[r] not in window:
                window.add(s[r])
            else:
                mx = max(mx,len(window))
                while s[r] in window:
                    window.remove(s[l])
                    l+=1
                window.add(s[r])
            r+=1
        mx = max(mx,len(window))
        return mx