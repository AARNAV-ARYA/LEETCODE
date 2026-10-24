class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            curr_sum  = sum(int(digits) for digits in str(nums[i]))
            if curr_sum == i:
                return i

        return -1 