class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        final_sum = 0

        for i in range(1,len(nums)+1):
            if len(nums) % i == 0:
                final_sum += nums[i-1]**2

        return final_sum
