class Solution:
    def climbStairs(self, n: int) -> int:
        a  = b =1
        for _ in range(n-1):
            if a<b:
                a= a+b
            else:
                b= a+b

        return max(a,b)
        1,2,3,4,5
        1,2,3,5,8
        0,1,1,2,3,5,8


