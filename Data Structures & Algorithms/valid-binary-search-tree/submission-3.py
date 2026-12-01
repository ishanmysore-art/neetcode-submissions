# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
            # keep track of the minimum and maximum values that a certain node can be when going through the tree
            
            def dfs(curr, minVal, maxVal):
                if not curr:
                    return True
                if not (minVal < curr.val < maxVal):
                    return False
                left, right = True, True
                if curr.left:
                    left = dfs(curr.left, minVal, curr.val)
                if curr.right:
                    right = dfs(curr.right, curr.val, maxVal)
                return left and right
            return dfs(root, float('-inf'), float('inf'))
