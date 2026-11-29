class Solution:
    def minWindow(self, s: str, t: str) -> str:
        #sliding window 

        #keep track of # of chars in window matching t somehow without counting duplicates
    
        res_l, res_r = 0,0
        res_cnt = float('inf')
        #max between res and sliding window length
        t_cnt = {}
        curr = {}

        for char in t:
            t_cnt[char] = t_cnt.get(char, 0) + 1

        l = 0
        count = 0
        for r in range(len(s)):
            if s[r] in t_cnt:
                curr[s[r]] = curr.get(s[r], 0) + 1
                if curr.get(s[r],0) <= t_cnt[s[r]]:
                    count += 1

            while l < r:
                if s[l] in t_cnt:
                    if curr[s[l]]-1 < t_cnt[s[l]]:
                        break
                    curr[s[l]] = curr.get(s[l], 0) - 1
                l += 1
            
            if count == len(t) and (r-l+1) < res_cnt:
                res_cnt = (r-l+1)
                res_l, res_r = l, r

        return s[res_l:res_r+1] if count == len(t) else ""