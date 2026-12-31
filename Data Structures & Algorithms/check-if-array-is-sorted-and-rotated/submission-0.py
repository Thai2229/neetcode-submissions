class Solution:
    def check(self, nums: List[int]) -> bool:
        pivot = nums[0]
        
        for i in range(1,len(nums)):
            if nums[i] < nums[i-1]:
                for i in range(i+1,len(nums)):
                    if nums[i] < nums[i-1] or nums[i] > pivot:
                        return False
                break
        
        return True 