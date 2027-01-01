# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Break problem into subproblems and iterate through each recursively

        # Check if p and q are valid nodes, if one is valid and the other isn't
        # then tree mismatch return False up the recursive calls
        # If both are empty nodes, then tree same, return True
        # If both are valid nodes, compare their values, if different, return False
        # If values are the same, then check their children and compare to see
        # if both sides are valid
        if not p and q:
            return False
        elif p and not q:
            return False
        elif not p and not q:
            return True
        elif p.val != q.val:
            return False

        left = self.isSameTree(p.left, q.left)
        right = self.isSameTree(p.right, q.right)

        if left == False or right == False:
            return False
        else:
            return True            
        
        
