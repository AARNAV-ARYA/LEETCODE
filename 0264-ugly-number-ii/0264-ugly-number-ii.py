class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1] * (n)
        i2, i3 ,i5 = 0 ,0 ,0

        for i in range(1,n):
            nexti2 = ugly[i2] * 2
            nexti3 = ugly[i3] * 3
            nexti5 = ugly[i5] * 5
        
            ugly[i] = min(nexti2 , nexti3 , nexti5)

            if ugly[i] == nexti2:
                i2+=1
            if ugly[i] == nexti3:
                i3+=1
            if ugly[i] == nexti5:
                i5+=1
        return ugly[-1] 

            