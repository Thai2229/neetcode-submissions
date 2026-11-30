# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #explore binary tree with dfs or bfs 
        #k size maxheap, if node < heap[0], add it to heap, then pop

        heap = []
        queue = deque()
        queue.append(root)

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
            
