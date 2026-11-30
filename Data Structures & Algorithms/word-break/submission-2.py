class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        memo = {}

        #dfs + memo, choose word in wordDict or not
        def dfs(index,curr):
            if index >= len(s):
                return curr == "" or curr in wordDict
            if (index,curr) in memo:
                return memo[(index,curr)]

            include = False
            if curr in wordDict:
                include = dfs(index,"")
            
            exclude = dfs(index+1,curr+s[index])
            
            memo[(index,curr)] = (include or exclude)
            return memo[(index,curr)]

        return dfs(0,"")
