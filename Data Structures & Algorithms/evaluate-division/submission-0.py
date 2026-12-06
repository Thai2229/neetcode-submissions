class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        
        #graph problem
        #solution: weighted adj list 
        """ex:
        adj = {
            "a": [("b", 4.0), ("c", 2.0)], a -> b with weight 4
            "b": [("a", 0.25), ("d", 5.0)],
            "c": [("a", 0.5)],
            "d": [("b", 0.2)]
        }"""

        #two things to add for each pair a -> b is 4 and b -> a is 1/4

        adj = defaultdict(list)
        
        for i in range(len(equations)):
            x, y = equations[i]
            val = values[i]

            adj[x].append((y,val))
            adj[y].append((x,1/val))
        
        def bfs(start, target):
            if start not in adj or target not in adj:
                return -1.0 

            visited = set()
            queue = deque()
            queue.append((start,1))
            visited.add(start)

            while queue:
                curr, product = queue.popleft()
                
                for nei in adj[curr]:
                    if nei[0] == target:
                        return product * nei[1]
                    
                    if nei[0] not in visited:
                        visited.add(nei[0])
                        queue.append((nei[0], product * nei[1]))
            
            return -1.0

        res = []

        for query in queries:
            start, end = query
            res.append(bfs(start,end))

        return res









