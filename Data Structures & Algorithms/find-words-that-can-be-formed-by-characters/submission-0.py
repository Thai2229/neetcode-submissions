class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        char_freq = {}
        res = 0

        for char in chars:
            char_freq[char] = char_freq.get(char, 0) + 1
        
        for word in words:
            copy = char_freq.copy()
            isWord = True 

            for char in word:
                if char in copy and copy[char] > 0:
                    copy[char] -= 1
                else:
                    isWord = False

            if isWord:
                res += len(word)

        return res 
            
