class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        #use bfs and literally go through every combination, convert deadends into hash for
        #lookup

        locks = set()
        for deadend in deadends:
            locks.add(deadend)

        res = 0
        queue = deque()
        queue.append("0000")
        if "0000" in locks:
            return -1

        #bfs
        while queue:
            res += 1
            for _ in range(len(queue)):
                curr = queue.popleft()
                if curr == target:
                    return res-1
                for i in range(len(curr)):
                    digit = int(curr[i])
                    up, down = str((digit+1) % 10), str((digit-1) % 10) 
                    up, down = curr[:i] + up + curr[i+1:], curr[:i] + down + curr[i+1:]

                    if up not in locks:
                        queue.append(up)
                        locks.add(up) #prevent revisitng 
                    if down not in locks:
                        queue.append(down)
                        locks.add(down)
        
        return -1
