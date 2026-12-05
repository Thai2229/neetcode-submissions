class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        def dfs(x, y, row, col):
            val = grid[x][y]

            for i in range(x, row):
                for j in range(y, col):
                    if grid[i][j] != val:
                        mid_row = (x + row) // 2
                        mid_col = (y + col) // 2

                        node = Node(True, False)

                        node.topLeft = dfs(x, y, mid_row, mid_col)
                        node.topRight = dfs(x, mid_col, mid_row, col)
                        node.bottomLeft = dfs(mid_row, y, row, mid_col)
                        node.bottomRight = dfs(mid_row, mid_col, row, col)

                        return node

            return Node(val, True)

        return dfs(0, 0, len(grid), len(grid[0]))