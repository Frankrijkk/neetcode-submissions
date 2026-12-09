class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posspeeds = zip(position,speed)
        posspeeds = sorted(posspeeds,key=lambda x:x[0],reverse=True)
        times= []
        for car in posspeeds:
            time = (target-car[0])/car[1]
            times.append(time)
        res=0
        stack = [times[0]]
        for i,t in enumerate(times):
            if stack and stack[-1]<t:
                stack.append(t)
            
        return len(stack)