# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        #call dfs, update children first i.e delete if target and leaf node
        #then check if current (i.e parent) now has leaf nodes
        #post order dfs travel


        def dfs(node):
            if node is None:
                return None 
            
            node.left = dfs(node.left)
            node.right = dfs(node.right)

            if node.left is None and node.right is None and node.val == target:
                return None 

            return node


        return dfs(root) 