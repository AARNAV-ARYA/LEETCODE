class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        rank = {}

        for i , ch in enumerate(order):
            rank[ch] = i

        for i in range(len(words) -1):
            word1 = words[i]
            word2 = words[i+1]
            found_difference = False # means order is no diff found now chcek the len to see the smaller should be in the front 
            for j in range(min(len(word1) , len(word2))):
                if rank[word1[j]] < rank[word2[j]]:
                    found_difference  = True # no need to check between both the words further True for now difference is found
                    break

                if rank[word1[j]] > rank[word2[j]]:
                    return False

            if not found_difference and  len(word1) > len(word2): # means order is no diff found now chcek the len to see the smaller should be in the front 
                return False

        return True
