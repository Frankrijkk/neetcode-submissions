class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        i,j= 0,0
        while j<n and i<m:
            if nums1[i]>=nums2[j]:
                for k in range(len(nums1)-2,i-1,-1):
                    nums1[k+1]=nums1[k]
                m+=1                
                nums1[i]=nums2[j]
                j+=1
            else:
                i+=1
        
        if i>=m:
          
            while j<n:
                nums1[i]=nums2[j]
                j+=1
                i+=1
