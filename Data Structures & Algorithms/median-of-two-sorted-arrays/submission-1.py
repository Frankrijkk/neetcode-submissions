class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # 
        # 1 3
        # 0
        # m =2, n =1
        # sum = 3
        #med = 1
        #med2 =0
        #rest = 1 - 0 -2 =-1 

        # 1 2 3 2 

        f,s = nums1,nums2
        if len(f)<len(s):
            f,s = s,f

        m = len(f)
        n = len(s)
        med = (m+n)//2
        l,r = 0,n-1
        while True:
            med2= (l+r)//2
            rest = med-med2-2
            # print(l,r,med2,rest)
            left1 =f[rest]  if rest>=0 else float("-inf")  # negative case TODO
            right1 = f[rest+1] if rest+1<m else float("inf")

            left2 = s[med2] if med2>=0 else float("-inf")
            right2 = s[med2+1] if med2+1<n else float("inf")
            # print(left1,right1)
            # print(left2,right2)
            # print(f,s)
            if left1<right2 and right1>=left2:
                if (m+n)%2 == 1:
                    return min(right1,right2)
                else:
                    return (max(left1,left2) + min(right1,right2))/2
            elif not right1>=left2:
                r= med2-1
            elif not left1<right2:
                l = med2+1
        