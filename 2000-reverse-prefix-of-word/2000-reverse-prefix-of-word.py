class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:

        if ch not in word:
            return word

        index = 0
        
        for i in range(len(word)):
            if word[i] == ch:
                index = i
                break

        return word[:index+1][::-1] + word[index+1:]
