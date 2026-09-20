class Solution:
    def reverseDegree(self, s: str) -> int:
        prod = 0 
        
        for i in range(1,len(s)+1):
            index = ord('z') - ord(s[i-1]) +1
            prod += index * i

        return prod
            