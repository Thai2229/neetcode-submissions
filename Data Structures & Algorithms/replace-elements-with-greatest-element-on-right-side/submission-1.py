class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        #iterate from right to left
        best = -1 
        res = [-1] * len(arr)

        for i in range(len(arr)-1, -1, -1):
            res[i] = best
            best = max(arr[i],best)

        return res  