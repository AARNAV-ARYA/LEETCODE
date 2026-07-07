class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        freq = Counter(nums)
        n=len(nums)

        mid = n//2
        a = nums[mid]

        if freq[a] >= 2:
            return False
        return True
