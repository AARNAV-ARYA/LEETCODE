class Solution:
    def check(self, nums: List[int]) -> bool:
        decrease = 0
        if nums == sorted(nums):
            return True
        if nums[-1] > nums[0]:
                decrease += 1
        
        for i in range(len(nums)-1):
            
            if nums[i] > nums[i+1]:
                decrease += 1

        if decrease <= 1:
            return True 
        else:
            return False