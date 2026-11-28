class Solution:
    def numSquares(self, n: int) -> int:

        #possible choices: 1 -> math.isqrt(n)
        #or math.isqrt(n-curr)

        #dfs needs to track current sum and return num of squares used 
        #min function to minimize number of squares used 

        memo = {}

        def dfs(curr):
            if curr == n:
                return 1
            if curr in memo:
                return memo[curr]
            
            best = float('inf')
            for i in range(math.isqrt(n-curr),0,-1):
                best = min(best,1+dfs(curr+i**2))
            
            memo[curr] = best
            return best

        return dfs(0)-1

    