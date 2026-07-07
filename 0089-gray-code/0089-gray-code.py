class Solution:
    def grayCode(self, n: int) -> List[int]:
        final = []
        for i in range(2**n): #can also use 1<<n like 1= 1 then if n =5, 1<<5 -> 100000 i.e 32 same as 2^n
            final.append(i^(i>>1))
        return final