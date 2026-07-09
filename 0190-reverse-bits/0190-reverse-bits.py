class Solution:
    def reverseBits(self, n: int) -> int:
        
        ans =0

        for _ in range(32):
            x = n & 1
            ans = (ans << 1) | x
            n  >>= 1
        return ans