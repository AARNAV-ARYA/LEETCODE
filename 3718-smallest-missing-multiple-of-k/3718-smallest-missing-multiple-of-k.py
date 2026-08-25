class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        for i in range(1,len(nums)+1):
            if i*k not in nums:
                return i*k
        return (i+1)* k