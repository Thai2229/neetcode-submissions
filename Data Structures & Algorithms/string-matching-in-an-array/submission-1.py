class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        temp = set()
        
        for i in range(len(words)):
            word = words[i]

            for j in range(len(words)):
                if i == j:
                    continue 
                
                if word in words[j]:
                    temp.add(word)
        
        res = []
        for word in temp:
            res.append(word)
        return res 

