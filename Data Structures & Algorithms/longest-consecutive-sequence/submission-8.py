class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
    
        #use hashet to identify potential start candidates, i.e if curr-1 not in set
        seen = set()
        for num in nums:
            seen.add(num)
            
        res = 0

        for num in nums:
            if num-1 not in seen:
                temp = 1
                while num+1 in seen:
                    temp += 1
                    num += 1
                res = max(res,temp)


        return res