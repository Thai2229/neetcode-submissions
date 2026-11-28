class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        #consider building backwards from the target?


        memo = {}

        def dfs(curr):
            if curr == target:
                return 1 
            if curr in memo:
                return memo[curr]
            
            res = 0

            for i in range(len(nums)):
                if curr + nums[i] <= target:
                    res += dfs(curr+nums[i])
            
            memo[curr] = res
            return res 

        return dfs(0)