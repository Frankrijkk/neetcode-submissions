class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        mx =0 
        for i,val in enumerate(heights):
            start=i
            while stack and stack[-1][1] >val:
                hi = stack.pop()
                area = (i-hi[0])*hi[1]
                mx = max(area,mx)
                start = hi[0]
            stack.append((start,val))
        while stack:
            hi = stack.pop()
            area = (len(heights)-hi[0])*hi[1]
            mx = max(area,mx)
        return mx