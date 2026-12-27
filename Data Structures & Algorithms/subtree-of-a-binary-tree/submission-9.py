# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def helper(root, subRoot):
        # compare root and subroot with DFS
        if not root and not subRoot:
            return True
        
        if not root or not subRoot:
            return False
        
        if root.val == subRoot.val:
            if not helper(root.left, subRoot.left): return False
            if not helper(root.right, subRoot.right): return False
            return True
        

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root or not subRoot:
            return False
        
        # if root == subroot, execute helper function
        if root.val == subRoot.val:
            if helper(root, subRoot): return True
        
        if root.left: 
            if self.isSubtree(root.left, subRoot): return True
        if root.right: 
            if self.isSubtree(root.right, subRoot): return True

        return False
