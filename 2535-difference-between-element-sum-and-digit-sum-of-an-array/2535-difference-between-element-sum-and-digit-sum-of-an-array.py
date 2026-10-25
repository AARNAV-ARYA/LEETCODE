class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        indi , total = 0 , 0
        for num in nums:
            indi += sum(int(digits) for digits in str(num))
            total += num

        return abs(total - indi)
