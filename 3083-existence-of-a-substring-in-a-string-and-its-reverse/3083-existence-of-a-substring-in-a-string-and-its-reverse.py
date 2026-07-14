class Solution:
    def isSubstringPresent(self, s: str) -> bool:
        for i in range(len(s)-1):
            string = s[i]+s[i+1]
            rev = s[::-1]
            if string in rev:
                return True
        return False
