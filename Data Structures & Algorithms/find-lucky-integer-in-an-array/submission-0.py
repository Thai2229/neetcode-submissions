class Solution:
    def findLucky(self, arr: List[int]) -> int:
        freq = {}

        for num in arr:
            freq[num] = freq.get(num, 0) + 1
        
        res = -1

        for key, value in freq.items():
            if key == value:
                res = max(res,key)
        
        return res