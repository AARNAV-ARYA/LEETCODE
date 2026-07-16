class Solution:
    def findLHS(self, nums: List[int]) -> int:
        freq = Counter(nums)
        max_count, count = 0, 0

        for x in nums:
            if x + 1 in freq:
                max_count = max(max_count, freq[x]+ freq[x+1])

        return max_count