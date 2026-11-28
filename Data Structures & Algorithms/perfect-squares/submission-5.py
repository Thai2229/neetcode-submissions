class Solution:
    def numSquares(self, n: int) -> int:

        #possible choices: 1 -> math.isqrt(n)
        #or math.isqrt(n-curr)

        #bottom up dp, use minimize function 

        dp = [float('inf')] * (n+1)
        dp[0] = 0

        for i in range(len(dp)):
            #second loop, in range (1, math.isqrt(n-i))
            for j in range(1,math.isqrt(n-i)+1):
                dp[i+j**2] = min(dp[i]+1,dp[i+j**2])

    
        return dp[n]
    