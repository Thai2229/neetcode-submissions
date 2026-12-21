class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        
        res = 0
        curr = nums[0]

        for i in range(1,len(nums)):
            res = max(res,curr)
            if nums[i] > nums[i-1]:
                curr += nums[i]
            else:
                curr = nums[i]
            
            res = max(res,curr)


        return res 