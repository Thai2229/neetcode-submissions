class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        #map each char to a number in increasing order
        #compare each word side by side in the array 

        freq = {}

        for i in range(len(order)):
            freq[order[i]] = i
        
        curr = words[0]
        for i in range(1,len(words)):
            for a, b in zip(curr, words[i]):
                if freq[b] < freq[a]:
                    return False
                elif freq[a] < freq[b]:
                    break
            else:
                if len(curr) > len(words[i]):
                    return False 
            
            curr = words[i]
        return True