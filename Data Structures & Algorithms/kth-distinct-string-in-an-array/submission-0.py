class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        seen = {}

        for s in arr:
            if s in seen:
                seen[s] = False
            else:
                seen[s] = True

        res = []

        for key, value in seen.items():
            if value == True:
                res.append(key)
        
        if len(res) > k-1:
            return res[k-1]
        else:
            return ""