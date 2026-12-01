# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:

        def recurse(curr, res):
            if not curr:
                res.append('e')
            else:
                res.append(str(curr.val))
            if curr and (curr.left or curr.right):
                res.append('[')
                res = recurse(curr.left, res)
                res.append(',')
                res = recurse(curr.right, res)
                res.append(']')
            return res
        
        return ''.join(recurse(root, []))

        

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # 1[2,3[4,5]]
        if not data:
            return None
        
        tree = None

        def find_val(i):
            val = ""
            while i < len(data) and (data[i].isdigit() or data[i] == '-' or data[i] == 'e'):
                if data[i] == 'e':
                    return None, i+1
                val += data[i]
                i += 1
            return int(val) if val else None, i

        def recurse(i):
            val, i = find_val(i)
            if val == None:
                return None, i

            tree = TreeNode(val)

            if i == len(data) or data[i] != '[':
                return tree, i

            i += 1 # consume [
            tree.left, i = recurse(i)
            i += 1 # consume ,
            tree.right, i = recurse(i)
            i += 1 # consume ]
            return tree, i
            
        return recurse(0)[0]