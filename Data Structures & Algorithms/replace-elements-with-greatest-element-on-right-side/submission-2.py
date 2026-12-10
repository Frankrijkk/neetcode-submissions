class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        mx = 0
        curr=-1
        for i in range(len(arr)-1,-1,-1):
            mx=max(mx,arr[i])
            arr[i]=curr
            curr = mx
   
        return arr