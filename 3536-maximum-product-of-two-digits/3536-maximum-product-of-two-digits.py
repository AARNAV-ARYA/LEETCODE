class Solution:
    def maxProduct(self, n: int) -> int:
        first, second = 0,0

        for x in str(n):
            x = int(x)
             
            if x >= first:
                second = first
                first = x

            elif x> second:
                second = x

        return first * second