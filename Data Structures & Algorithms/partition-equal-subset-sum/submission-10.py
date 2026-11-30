class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        #you aim to partition one subset into half of the sum 

        target = sum(nums)
        if target % 2 == 1:
            return False
        
        target = target // 2

        memo = {}
        #keep track of current sum and index

        def dfs(index, curr):
            if curr == target:
                return True
            if index >= len(nums):
                return False
            if (index,curr) in memo:
                return memo[(index,curr)]

            include = False
            if curr + nums[index] <= target:
                include = dfs(index+1,curr + nums[index])

            exclude = dfs(index+1,curr)

            memo[(index,curr)] = (include or exclude)
            return memo[(index,curr)]
        
        return dfs(0,0)