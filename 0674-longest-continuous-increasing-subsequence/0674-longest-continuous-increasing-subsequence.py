class Solution:
    def findLengthOfLCIS(self, nums: List[int]) -> int:
        max_count,count = 1,1

        if len(nums) == 0:
            return 0


        for i in range(len(nums)-1):
            if nums[i] < nums[i+1]:
                count += 1
                max_count = max(max_count, count)
            else:
                count = 1

        return max_count