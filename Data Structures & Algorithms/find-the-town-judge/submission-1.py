class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        adj = {}
        count = {}

        for a, b in trust:
            adj[a] = True 
            count[b] = count.get(b,0)+1

        for key, value in count.items():
            if value == n-1 and key not in adj:
                return key 
        
        return -1
