class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in list(s):
            if c in "[{(":
                stack.append(c)
            else:
                if len(stack)==0:
                    return False
                curr = stack.pop()
                if curr == "{" and c !="}":
                    return False
                if curr == "[" and c !="]":
                    return False
                if curr == "(" and c !=")":
                    return False

        if len(stack) == 0:
            return True
        return False