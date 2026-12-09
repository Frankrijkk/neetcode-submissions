class MinStack:

    def __init__(self):
        self.stack = []   
        self.mn = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.mn or val<self.mn[-1]:
            self.mn.append(val)
        else:
            self.mn.append(self.mn[-1])

    def pop(self) -> None:
        self.mn.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mn[-1]
