class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        #create dict that stores if the index is a vowel string
        #then loop throught queries 

        prefix = [0] * len(words)
        vowels = {"a": 1, "e": 1, "i": 1, "o":  1, "u": 1}

        if words[0][0] in vowels and words[0][-1] in vowels:
            prefix[0] = 1

        for i in range(1,len(words)):
            word = words[i]
            if word[0] in vowels and word[-1] in vowels:
                prefix[i] = prefix[i-1] + 1
            else:
                prefix[i] = prefix[i-1]

        print(prefix)

        res = []

        for query in queries:
            start, end = query[0] - 1, query[1]
            if start >= 0:
                res.append(prefix[end] - prefix[start])
            else:
                res.append(prefix[end])      
      
        return res 





        