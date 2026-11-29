class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        memo = {}
        n = len(stoneValue)

        def dfs(curr):
            if curr == n:
                return 0

            if curr in memo:
                return memo[curr]

            best = float('-inf')
            total = 0

            for i in range(curr, min(curr+3, n)):
                total += stoneValue[i]
                best = max(best, total - dfs(i+1))

            memo[curr] = best
            return best

        res = dfs(0)

        if res > 0:
            return "Alice"
        elif res < 0:
            return "Bob"
        else:
            return "Tie"