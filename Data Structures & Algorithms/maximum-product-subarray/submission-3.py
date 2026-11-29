class Solution:
    def maxProduct(self, nums: List[int]) -> int: 

        res = float('-inf')

        #keep a running track of the curr_min and curr_max since
        #multiplying by - flips curr_min to curr_max and vice versa

        curr_min = 1
        curr_max = 1

        for num in nums:
            prev_min, prev_max = curr_min, curr_max
            curr_max = max(num, prev_min * num, prev_max * num)
            curr_min = min(num, prev_min * num, prev_max * num)

            res = max(res,curr_max)

        return res