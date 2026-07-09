class Solution:
    def firstPalindrome(self, words: List[str]) -> str:

        for x in words:
            left , right  = 0, len(x)-1
            while left <= right:
                if x[left] != x[right]:
                    break
                left +=1
                right -=1
            else:
                return x
        return ""
