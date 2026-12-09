class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i,val in enumerate(tokens):
            if val in "+-*/":
                n2 = stack.pop()
                n1 = stack.pop()
                if val =="+":
                    stack.append(n1+n2)
                if val =="*":
                    stack.append(n1*n2)
                if val =="-":
                    stack.append(n1-n2)
                if val =="/": 
                    stack.append(int(n1/n2))
            else:
                stack.append(int(val))
        return stack.pop()