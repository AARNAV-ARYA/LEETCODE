class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        
        ans =0

        arr = [int(x) for x in str(n)]

        for x in set(arr):
            ans += arr.count(x)*x

        return ans 