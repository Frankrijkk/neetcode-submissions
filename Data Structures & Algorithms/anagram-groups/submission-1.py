class Solution:
    
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        setToRes = {}
        for word in strs:
            letters = str(sorted(word))
            if setToRes.get(letters):
                setToRes[letters].append(word)
            else:
                setToRes[letters]=[word]
        return list(setToRes.values())
