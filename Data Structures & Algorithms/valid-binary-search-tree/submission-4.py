# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        if not root:
            return True
        
        q = collections.deque()
        q.append((root, float('-inf'), float('inf')))

        while q:
            for i in range(len(q)):
                curr, minval, maxval = q.popleft()
                if not (minval < curr.val < maxval):
                    return False
                if curr.left:
                    q.append((curr.left, minval, curr.val))
                if curr.right:
                    q.append((curr.right, curr.val, maxval))
        
        return True
            