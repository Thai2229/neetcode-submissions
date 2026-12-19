class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = []

        for i in range(numRows):
            row = [1]

            #loop through indexs 1 -> size - 1, start and end set to 1 already
            for j in range(1, i):
                row.append(res[i-1][j]+res[i-1][j-1])

            if i > 0:
                row.append(1)

            res.append(row)
        
        return res