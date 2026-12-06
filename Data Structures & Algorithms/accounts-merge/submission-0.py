class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        #bfs way + adj list 

        #ex: neet@gmail.com -> neet_dsa@gmail.com -> 

        adj = defaultdict(list)
        email_map = {}

        for account in accounts:
            name = account[0]

            # Handle accounts with only one email
            if len(account) == 2:
                adj[account[1]] = adj[account[1]]
                email_map[account[1]] = name

            for i in range(1, len(account) - 1):
                adj[account[i]].append(account[i + 1])
                adj[account[i + 1]].append(account[i])

                email_map[account[i]] = name
                email_map[account[i + 1]] = name

        visited = set()

        def bfs(email):
            queue = deque([email])
            visited.add(email)
            res = [email]

            while queue:
                curr = queue.popleft()

                for email in (adj[curr]):
                    if email not in visited:
                        visited.add(email)
                        queue.append(email)
                        res.append(email)
            
            return sorted(res) 

        res = []

        for email in adj:
            if email not in visited:
                res.append([email_map[email]] + bfs(email))
        

        return res