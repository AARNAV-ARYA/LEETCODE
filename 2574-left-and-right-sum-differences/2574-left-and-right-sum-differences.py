class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        left ,right = 0 ,sum(nums)
        final = []

        for x in nums:
            right -= x

            final.append(abs(left - right))

            left += x
        return final

