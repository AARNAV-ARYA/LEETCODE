class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        increasing  = 1
        decreasing  = 1
        max_both = 1
        if len(set(nums)) == 1:
            return 1

        for i in range(len(nums)-1):
            if nums[i] < nums[i+1]:
                increasing += 1
                max_both = max(max_both, increasing)
            else:
                increasing = 1
            if nums[i] > nums[i+1]:
                decreasing += 1
                max_both = max(max_both, decreasing)
            else:
                decreasing  = 1

        return max_both

