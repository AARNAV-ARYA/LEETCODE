class Solution:
    def thousandSeparator(self, n: int) -> str:
        count = 0 
        s = str(n)
        ans = []

        for i in range(len(s)-1,-1,-1):
            if count == 3:
                ans.append('.')
                count =0

            ans.append(s[i])
            count +=1 

        return "".join(reversed(ans))