class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        if len(heights)==0:
            return heights[0]
        mx = 0
        stack = [] # tuples (starting_index,height)
        for i in range(len(heights)):

            # print(stack,i)

            starting = i 
            while stack and heights[i]<stack[-1][1]:

                vals = stack.pop()
                
                area = (i-vals[0])*vals[1]
                starting = vals[0]
                mx = max(area,mx)
                # print("popped: ",vals,"area - ",area)
                
            stack.append((starting,heights[i]))
        
        # print(stack)
        while stack:
            vals = stack.pop()
                
            area = (len(heights)-vals[0])*vals[1]
            starting = vals[0]
            mx = max(area,mx)
            # print("popped: ",vals,"area - ",area)
        return mx