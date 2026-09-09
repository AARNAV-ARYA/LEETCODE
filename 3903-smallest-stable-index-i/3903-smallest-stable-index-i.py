class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        score = 0 
        for i in range(len(nums)):
            maxi = max(nums[0:i+1])
            mini = min(nums[i:len(nums)])

            score = maxi - mini
            if score <= k :
                return i
        

        return -1
