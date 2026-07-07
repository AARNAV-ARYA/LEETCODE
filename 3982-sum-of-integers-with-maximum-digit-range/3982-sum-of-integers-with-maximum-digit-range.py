class Solution:
    def maxDigitRange(self, nums: list[int]) -> int:
        ranges = []

        for x in nums:
            digits = [int(d) for d in str(x)]
            diff = max(digits) - min(digits)
            ranges.append(diff)

        max_range = max(ranges)

        ans = 0
        for i in range(len(nums)):
            if max_range == ranges[i]:
                ans += nums[i]

        return ans