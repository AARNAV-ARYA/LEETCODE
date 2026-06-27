class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        left = 0 
        total = sum(nums)

        for i in range(len(nums)):
            right  = total - nums[i] - left
            if right == left:
                return i
                
            else:
                left += nums[i]

        return -1