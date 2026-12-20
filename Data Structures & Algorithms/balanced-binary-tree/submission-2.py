# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # def maxHeight(self,root):
    #     if not root:
    #         return 0
    #     return 1 + max(self.maxHeight(root.right),self.maxHeight(root.left))
    def countHeight(self,root):
        if root is None:
            return (0,True)

        countleft = self.countHeight(root.left)
        countRight = self.countHeight(root.right)
        balanced =abs(countleft[0]-countRight[0])<=1 and countleft[1] and countRight[1]
        
        return (1 + max(countRight[0],countleft[0]),balanced)
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True 
        countleft = self.countHeight(root.left)
        countRight = self.countHeight(root.right)
        return abs(countleft[0]-countRight[0])<=1 and countleft[1] and countRight[1]
        

        