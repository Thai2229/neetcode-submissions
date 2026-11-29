class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #use a stack, add to stack current temperature
        #keep popping temperatures from stack while current temperatures > stack[-1]

        #(temperature, index)
        stack = []

        res = [0] * (len(temperatures))

        for i in range(len(temperatures)):
            
            while stack and stack[-1][0] < temperatures[i]:
                temp = stack.pop()
                res[temp[1]] = i - temp[1]

            stack.append((temperatures[i],i))
        
        return res