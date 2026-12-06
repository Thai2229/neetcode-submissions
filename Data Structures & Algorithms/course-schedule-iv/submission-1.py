class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        #[pre-req, course]

        #brute force method is realistically the only method
        #pre-reqs = [[1,0],[2,1],[3,2]] | queuries = [[0,1],[3,1]]
        #[false, true] | 1->2->3 and 0->1

        adj = {i: [] for i in range(numCourses)} #holds course -> prereq

        for courses in prerequisites:
            adj[courses[1]].append(courses[0])


        prereqs = {i: set() for i in range(numCourses)} #holds course -> all prereqs 

        #use dfs to traverse adj list   
        memo = {}

        def dfs(course):          
            all_prereqs = set()
            if course in memo:
                return memo[course]

            for pre in adj[course]:
                all_prereqs.add(pre)#add current prereq 
                all_prereqs.update(dfs(pre)) #all prereqs from its children
            
            memo[course] = all_prereqs 
            prereqs[course] = all_prereqs
            return all_prereqs

        #call dfs on every course
        for i in range(numCourses):
            dfs(i)

        res = []

        #querying 
        for query in queries:
            if query[0] in prereqs[query[1]]:
                res.append(True)
            else:
                res.append(False)

        return res 