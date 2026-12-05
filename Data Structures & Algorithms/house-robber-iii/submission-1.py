# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        #some sort of dp? -> special property
        #either rob current node or next node and return the max from that 

        #if you choose to rob a house you cannot rob the children
        #base cases: if you can rob and your at a leaf, rob it 

        memo = {}

        def dfs(node):
            if node is None:
                return 0
            if node.left is None and node.right is None:
                return node.val 
            if node in memo:
                return memo[node]

            #either rob current node or rob its children and return the max from that
            best = 0
            rob = node.val
            skip = 0

            if node.left:
                rob += dfs(node.left.left) + dfs(node.left.right)
            if node.right:
                rob += dfs(node.right.left) + dfs(node.right.right) 

            skip = dfs(node.left) + dfs(node.right)

            best = max(rob, skip)
            memo[node] = best

            return best 


        return dfs(root)

