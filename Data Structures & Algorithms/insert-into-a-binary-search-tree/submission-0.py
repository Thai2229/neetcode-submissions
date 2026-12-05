# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        
        #BST property: Anything to the left < root && anything to the right > root 
        if root == None:
            return TreeNode(val,None,None)

        def dfs(node):
            
            if val > node.val and node.right:
                return dfs(node.right)
            
            if val < node.val and node.left:
                return dfs(node.left)

            return node 

        curr = dfs(root)
        if val < curr.val:
            curr.left = TreeNode(val,None,None)
        else:
            curr.right = TreeNode(val,None,None)

        return root



