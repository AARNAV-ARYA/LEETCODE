class Solution:
    def smallestPalindrome(self, s: str) -> str:

        final = []

        if len(s) <= 1:
            return s

        length = len(s) // 2
        middle = s[length]  #only used in the case of odd because middle is not changed 
        new = sorted(s[:length])

    
        if len(s) % 2 == 0: #even then till middle reverse 
            final = new[:] + new[:][::-1]
        else:
            final = new[:length] + [middle] + new[:length][::-1] # [] in the middle is imp as others are a list and this is a string or we can do middle = list(s[length])

        return "".join(final)



