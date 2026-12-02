class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        #not a great problem because worst case for binary search is o(n) anyways
        

        for i in range(len(nums)):
            if nums[i] == target:
                return True
        
        return False
        