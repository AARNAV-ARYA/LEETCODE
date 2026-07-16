class Solution:
    def minSubsequence(self, nums: List[int]) -> List[int]:
        total = sum(nums)
        nums.sort(reverse = True)


        s_sum = 0

        for i in range(len(nums)):
            s_sum += nums[i]
            if s_sum > total - s_sum:
                return nums[:i+1]
                break

