class Solution:
    def checkString(self, s: str) -> bool:
        a_index, b_index = [], []
        n = 'a'
        m = 'b'
        if n not in s:
            return True 
        if m not in s:
            return True
        for i in range(len(s)):
            
            if s[i] == 'a':
                a_index.append(i)
            if s[i] == 'b':
                b_index.append(i)

        if max(a_index) < min(b_index):
            return True
        else:
            return False