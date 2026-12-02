class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        #consider taking sum of array  
        #also the largest number is something to take into account too

        max_num = nums[0]
        for num in nums:
            max_num = max(max_num,num)

        #best subarray you can make is max(target, sum(nums) // k) and worst case
        #is sum(nums), maybe perform binary search on these bounds? 

        l, r = max(max_num, sum(nums) // k), sum(nums)

        def valid(target, k):
            k-=1
            curr_sum = 0
            for i in range(len(nums)):
                if curr_sum + nums[i] <= target:
                    curr_sum += nums[i]
                elif k > 0:
                    curr_sum = nums[i]
                    k -= 1
                else:
                    return False

            return True 

        #binary search
        print(l)
        print(r)

        while l < r:
            mid = (l+r) // 2

            if valid(mid,k):
                r = mid
            else:
                l = mid + 1
        
        return l

