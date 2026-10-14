class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        
        nums.sort(key = abs)

        mid = len(nums)//2

        return sum(x*x for x in nums[mid:]) - sum(x*x for x in nums[:mid])
        

            
