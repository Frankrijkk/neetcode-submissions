class Solution:

    def encode(self, strs: List[str]) -> str:
        result= ""
        for l in strs:
            result+=l
            result+="\0x1d"

        return result

    def decode(self, s: str) -> List[str]:
        return s.split("\0x1d")[:-1]