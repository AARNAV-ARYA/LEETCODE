class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i ,j = 0 , len(s) -1
        count = 0

        while i<=j:
            if s[i] == s[j]:
                return i

            i+=1
            j-=1
        return -1