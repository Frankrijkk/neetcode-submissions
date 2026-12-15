class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posspeeds = zip(position,speed)

        posspeeds = sorted(posspeeds,key= lambda ps:ps[0],reverse=True)
        times = []
        for i,val in enumerate(posspeeds):
            t = (target - val[0])/val[1]
            times.append(t)
        stack = []

        for i,val in enumerate(times):
            if not stack or stack[-1] <val:
                stack.append(val)
            
        return len(stack)