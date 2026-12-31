class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        inc, dec = 0, 0

        for i in range(1,len(nums)):
            if nums[i] > nums[i-1]:
                inc += 1
            elif nums[i] < nums[i-1]:
                dec += 1
            else:
                inc += 1
                dec += 1
                
        if inc == len(nums)-1 or dec == len(nums)-1:
            return True

        return False