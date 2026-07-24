class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        new = sorted(heights)
        count = 0

        for i in range(len(heights)):
            if heights[i] != new[i]:
                count += 1

        return count 