class Solution:
    def maxDistinctElements(self, nums: List[int], k: int) -> int:
        nums.sort()
        last = float("-inf")
        ans = 0

        for x in nums:
            candidate = max(x - k, last +1) #+1 because there may be times when last = x so dont want same element 

            if candidate <= x+k:
                ans += 1
                last = candidate

        return ans


