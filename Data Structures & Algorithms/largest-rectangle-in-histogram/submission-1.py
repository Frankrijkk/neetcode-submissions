class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        mx = 0
        stack = []
        mxheight = max(heights)
        # we check all windows l,r with increasing r then increasing l 
        for i in range(1,mxheight+1):
            for val in heights:
                # print(val,i)
                if val<i:
                    # print("calculating area :",stack,i)
                    area=0
                    while stack:
                        area+=stack.pop()
                    # print(area,"area")
                    mx= max(mx,area)
                else:
                    # print("adding this to stack: ",stack,i)
                    stack.append(i)
            area=0
            # print("end of loop, calculating area for:",stack)
            while stack:
                area+=stack.pop()
            mx= max(mx,area) 
            # print(area,"area")
        return mx