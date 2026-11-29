# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #create a k size heap, use dfs or bfs to explore tree


        queue = deque()
        queue.append(root)
        #maxheap btw so negative
        heap = []

        while queue:
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

            heapq.heappush(heap,-node.val)
            if len(heap) > k:
                heapq.heappop(heap)
        
        return -heap[0]
            
            
