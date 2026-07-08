class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        freq = Counter(nums)

        for x in nums:
            if freq[x] == 1 and x %2 == 0:
                return x

        return -1