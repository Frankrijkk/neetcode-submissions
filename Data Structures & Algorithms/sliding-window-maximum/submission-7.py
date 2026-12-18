from queue import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        mxes = []
        l,r = 0,0
        while r<len(nums):

            while q and nums[q[-1]] < nums[r]:
                # print(q)
                q.pop()
            
            q.append(r)
            # print("app",q,"lr", l,r)
            while q and q[0] < l:
                # print("poppleft",q)
                q.popleft()
            
            if q and r-l+1>=k:
                # print(q,mxes,nums[q[0]],"lr",l,r)
                mxes.append(nums[q[0]])
                l+=1
            r+=1
        return mxes