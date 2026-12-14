class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ops = {"+","C","D"}
        record = []
        s = 0
        for op in operations:
            if not op in ops:
                record.append(int(op))
                s +=int(op)
            else:
                if op == "+":
                    s+=record[-1]+record[-2]
                    record.append(record[-1]+record[-2])
                   
                    
                elif op=="C":
                    n = record.pop()
                    
                    s-=n
                elif op == "D":
                    s+=record[-1]*2
                    record.append(record[-1]*2)
                    
        return s