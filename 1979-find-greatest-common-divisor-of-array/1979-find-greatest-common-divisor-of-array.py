class Solution:
    def findGCD(self, nums: List[int]) -> int:

        

        def gcd(a,b):
            while b != 0:
                a,b = b, a%b
            return a 

        return gcd(min(nums),max(nums)) #more better complexity than the sorting(nlog n) and min max is O(n)+O(n)= O(n)

        