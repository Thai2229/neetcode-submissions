class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        
        #valid of arr.length >= 3
        #valid of array sorted in ascending order, the descending from peak

        #ex: [1,2,3,5,3,2,1]
        #here 5 is the peak

        #MountArray.get(k), MountArray.length(), at most 100 .get() calls
        #how to find the peak? then we could do binary search on both left and right side


        #find peak code 
        l, r = 0, mountainArr.length()-1

        #compare mid + 1

        while l < r:
            mid = (l+r) // 2

            if mountainArr.get(mid) < mountainArr.get(mid+1):
                l = mid + 1
            else:
                r = mid 
        
        peak = l

        l, r = 0, peak
        while l < r:
            mid = (l+r) // 2
            mid_num = mountainArr.get(mid)
            if mid_num == target:
                return mid
    
            if mid_num > target:
                r = mid 
            else:
                l = mid + 1
        
        if mountainArr.get(l) == target:
            return l 

        l, r = peak, mountainArr.length()-1
        while l < r:
            mid = (l+r) // 2
            mid_num = mountainArr.get(mid)
            if mid_num == target:
                return mid

            if mid_num > target:
                l = mid + 1
            else:
                r = mid 

        if mountainArr.get(l) == target:
            return l 

        return -1 




