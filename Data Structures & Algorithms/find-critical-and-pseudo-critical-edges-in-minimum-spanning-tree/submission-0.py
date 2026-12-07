class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        #first step is to figure out how to determine if an edge belongs to an MST
        
        #key intuition, if removing an edge causes MST to be disconnected or 
        #total cost of MST to rise, it's a critical edge
        #elif neither of that is true, you then check if the edge is psuedo-critical
        #you check if adding in that edge gives you an MST = to main MST val, if so
        #psuedo critical 


        #kruskal + union find here
        def kruskal(exclude=-1, force=-1):
            #union find code
            parent = list(range(n))
            size = [1] * n

            cost = 0
            count = 0

            def find(x):
                if parent[x] != x:
                    parent[x] = find(parent[x])

                return parent[x]

            def union(a, b):
                root_a = find(a)
                root_b = find(b)

                if root_a == root_b:
                    return False

                if size[root_a] < size[root_b]:
                    root_a, root_b = root_b, root_a

                parent[root_b] = root_a
                return True

            #kruskal code 
            if force != -1:
                a, b, weight = edges[force]
                union(a, b)
                cost += weight
                count += 1

            for weight, a, b, index in edge_copy:
                if index == exclude:
                    continue

                if union(a, b):
                    cost += weight
                    count += 1

                if count == n - 1:
                    return cost

            return float("inf")



        #edges should also be sorted in ascending order in tuple format:
        #edge: (weight, a, b)
        edge_copy = []

        for i, edge in enumerate(edges):
            edge_copy.append((edge[2], edge[0], edge[1], i))

        edge_copy.sort()
            

        critical = []
        psuedo = []

        original_cost = kruskal()

        for i in range(len(edges)):
            if kruskal(exclude=i) > original_cost:
                critical.append(i)
            elif kruskal(force=i) == original_cost:
                psuedo.append(i)




        res = [critical,psuedo]
        return res