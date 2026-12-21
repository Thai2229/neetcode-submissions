class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        #keep two windows, increasing and decrease

        if len(nums) == 1:
            return 1 

        res = 0

        inc_curr = 1
        dec_curr = 1

        for i in range(1,len(nums)):
            if nums[i] > nums[i-1]:
                inc_curr += 1
            else:
                inc_curr = 1
            
            if nums[i] < nums[i-1]:
                dec_curr += 1
            else:
                dec_curr = 1

            res = max(inc_curr,dec_curr,res)

        return res 
