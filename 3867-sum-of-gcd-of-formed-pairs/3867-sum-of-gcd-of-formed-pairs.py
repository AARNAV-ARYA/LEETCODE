class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        prefix = []

        def gcd(a,b):
            while b !=0 :
                a, b = b , a%b
            return a 

        mx = 0
        for i in range(len(nums)):
            mx = max(mx,nums[i])
            prefix.append(gcd(mx,nums[i]))

        prefix.sort()

        left, right = 0, len(nums) - 1
        sum1 = 0

        while left < right:
            sum1 += gcd(prefix[left] , prefix[right])
            left += 1
            right -=1 
        return sum1

            