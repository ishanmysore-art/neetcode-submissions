# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # bfs approach

        if not root:
            return True
        
        q = collections.deque()
        minVal, maxVal = float('-inf'), float('inf')
        q.append((root, minVal, maxVal))

        while q:
            for i in range(len(q)):
                curr, minCurr, maxCurr = q.popleft()
                if not (minCurr < curr.val < maxCurr):
                    return False
                if curr.left:
                    q.append((curr.left, minCurr, curr.val))
                if curr.right:
                    q.append((curr.right, curr.val, maxCurr))
        
        return True
                