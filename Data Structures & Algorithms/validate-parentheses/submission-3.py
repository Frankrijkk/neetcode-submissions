class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {
            "{":"}",
            "[":"]",
            "(":")"
        }
        for c in list(s):
            if c in "[{(":
                stack.append(c)
            else:
                if len(stack)==0:
                    return False
                curr = stack.pop()
                if mapping[curr] != c:
                    return False

        if len(stack) == 0:
            return True
        return False