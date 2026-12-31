class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        freq = {}

        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1

        for key, value in freq.items():
            if value % 2 != 0:
                return False

        return True 