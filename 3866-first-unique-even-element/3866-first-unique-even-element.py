class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        

        for x in nums:
            if nums.count(x) == 1 and x % 2 == 0:
                return x
        return -1 