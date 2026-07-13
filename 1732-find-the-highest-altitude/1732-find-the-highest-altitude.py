class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        max_gain = 0

        count  = 0
        for x in gain:
            count += x

            if count >max_gain:
                max_gain = count

        return max_gain