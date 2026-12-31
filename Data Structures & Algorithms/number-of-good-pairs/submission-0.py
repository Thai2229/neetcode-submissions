class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        seen = {}
        res = 0

        for num in nums:
            if num not in seen:
                seen[num] = 1
            else:
                res += seen[num]
                seen[num] += 1

        return res 
