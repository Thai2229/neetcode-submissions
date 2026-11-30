class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #run bfs from all rotten fruits at the same time?
        #rescan through array, if theres a fresh fruit still then return -1
        #else return minutes

        queue = deque() 
        rows, cols = len(grid), len(grid[0])
        one_cnt = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    queue.append((i,j))
                if grid[i][j] == 1:
                    one_cnt += 1
        #queue stores (row,col) 
        if one_cnt == 0:
            return 0
        time = 0

        #[1,1,0]
        #[0,1,1]
        #[0,1,2]
        while queue:
            to_add = []
            time += 1

            while queue:
                r, c = queue.popleft()
                for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
                    nr, nc = r+dr, c+dc
                    if nr >= 0 and nr < rows and nc >= 0 and nc < cols:
                        if grid[nr][nc] == 1:
                            to_add.append((nr,nc))
                            grid[nr][nc] = 2

            for r,c in to_add:
                queue.append((r,c))
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    return -1

        return time-1
                