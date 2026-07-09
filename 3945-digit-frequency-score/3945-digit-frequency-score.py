class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        
        ans =0

        freq = Counter(str(n))

        for x in set(str(n)):
            ans += freq[x] * int(x)

        return ans 