class Solution:
    def integerBreak(self, n: int) -> int:
        
    #top down approach, return max product, track whatever is left of n to use
    #maximize so max function fs

        memo = {}

        def dfs(curr):
            if curr == 0:
                return 1
            if curr in memo:
                return memo[curr]
            
            best = 0
            for i in range(1,curr+1):
                if i == n:
                    continue 
                best = max(best,i*dfs(curr-i))
            
            memo[curr] = best
            return best     


        return dfs(n)
