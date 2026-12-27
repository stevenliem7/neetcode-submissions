# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def process(root, subRoot):
            # for root, perform pre-order DFS until root.val = subRoot.val
            def recurse(root):
                if not root:
                    return
                if root.val == subRoot.val:
                    return root
                if root.left: return recurse(root.left)
                if root.right: return recurse(root.right)
        
            start = recurse(root)
            if not start:
                return False
            print(start.val)

            def helper(root, subRoot):
                # DFS all the way down, then compare
                if not root and not subRoot:
                    return True
                
                if not root or not subRoot:
                    return False
                
                print(root.val, subRoot.val)
                if root.val == subRoot.val:
                    if helper(root.left, subRoot.left) is False: return False
                    if helper(root.right, subRoot.right) is False: return False
                    return True
                
                return False
            
            return helper(start, subRoot)
    
        if not subRoot:
            return True
        if not root:
            return False
        
        return (process(root, subRoot)
            or self.isSubtree(root.left, subRoot)
            or self.isSubtree(root.right, subRoot))
        