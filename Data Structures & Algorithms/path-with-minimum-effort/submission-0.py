class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows, cols = len(heights), len(heights[0])

        heap = [(0, rows - 1, cols - 1)]
        visited = set()

        while heap:
            effort, row, col = heapq.heappop(heap)

            if (row, col) in visited:
                continue

            visited.add((row, col))

            if row == 0 and col == 0:
                return effort

            for dr, dc in [(0,1), (1,0), (-1,0), (0,-1)]:
                nr, nc = row + dr, col + dc

                if (0 <= nr < rows and 0 <= nc < cols
                    and (nr, nc) not in visited):

                    diff = abs(heights[row][col] - heights[nr][nc])

                    new_effort = max(effort, diff)

                    heapq.heappush(heap, (new_effort, nr, nc))

        return 0