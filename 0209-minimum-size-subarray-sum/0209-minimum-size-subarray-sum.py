class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left ,total = 0 , 0
        count, min_count = float('inf'),float('inf')
        for i in range(len(nums)):
            total += nums[i]
            
            while total >= target:
                min_count = min(min_count, i - left + 1)
                total -= nums[left]
                left += 1

            
        if min_count == float("inf"):
            return 0
        return min_count


