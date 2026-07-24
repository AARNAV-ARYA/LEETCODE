class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()
        return sum(nums[::2]) #from start after skipping 2 elements it will give the element for sum 