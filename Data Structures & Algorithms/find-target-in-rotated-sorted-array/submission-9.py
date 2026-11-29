class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #binary search to find the pivot point

        l, r = 0, len(nums)-1
        while l < r:
            mid = (r+l)//2

            if nums[mid] > nums[r]:
                l = mid + 1
            elif nums[mid] < nums[r]:
                r = mid 
         
        pivot = l
        if nums[pivot] == target:
            return pivot

        if target > nums[-1]:
            l, r = 0, pivot - 1
        else:
            l, r = pivot, len(nums) - 1

        while l < r:
            mid = (r+l)//2
            if nums[mid] == target:
                return mid

            if nums[mid] > target:
                r = mid
            else:
                l = mid + 1
        
        if l <= r and nums[l] == target:
            return l
        else:
            return -1

