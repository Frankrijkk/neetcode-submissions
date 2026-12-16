class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m = len(nums1)
        n = len(nums2)

        merged = []
        l,r =0,0
        while l<len(nums1) or r<len(nums2):
            # print(merged,l,r)
            if r>=len(nums2):
                merged.append(nums1[l])
                l+=1
            elif l>=len(nums1):
                merged.append(nums2[r])
                r+=1
            else:
                if nums1[l]>nums2[r]:
                    merged.append(nums2[r])
                    r+=1
                else:
                    merged.append(nums1[l])
                    l+=1
        # print(merged)
        res = len(merged)/2
        # print(res)
        if res != len(merged)//2:
            return merged[int(res)]
        else:
            return merged[int(res)-1]/2+merged[int(res)]/2
