# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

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

        if not root or not subRoot:
            return False
        
        # if root == subroot, execute helper function
        if root.val == subRoot.val:
            print("val checked")
            if helper(root, subRoot): return True
        
        if root.left: 
            if self.isSubtree(root.left, subRoot): return True
        if root.right: 
            if self.isSubtree(root.right, subRoot): return True

        return False
