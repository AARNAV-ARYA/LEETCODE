class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        x = 0

        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                nums[i],nums[x] = nums[x],nums[i]
                x += 1
        return nums
