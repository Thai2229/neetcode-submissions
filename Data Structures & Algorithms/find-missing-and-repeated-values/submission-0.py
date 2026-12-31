class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        seen = set()
        res = [0] * 2

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] in seen:
                    res[0] = grid[i][j]
                else:
                    seen.add(grid[i][j])
        
        for x in range(1, len(grid) ** 2 + 1):
            if x not in seen:
                res[1] = x

        return res 

