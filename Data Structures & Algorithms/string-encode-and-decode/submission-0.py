class Solution:

    def encode(self, strs: List[str]) -> str:
        result= ""
        for l in strs:
            result+=l
            result+="<sep>"

        return result

    def decode(self, s: str) -> List[str]:
        return s.split("<sep>")[:-1]