class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)==0:
            return 0
        l,r=0,1
        mx=0
        window = set([s[0]])
        while r<len(s):
            if s[r] not in window:
                window.add(s[r])
                r+=1
            else:
                mx=max(r-l,mx)
                while s[r] in window:
                    window.remove(s[l])
                    l+=1
        mx=max(r-l,mx)
        return mx