class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        mini  , maxi =min(nums) , max(nums)
        min_idx , max_idx = 0 , 0
        n = len(nums)

        for i in range(len(nums)):
            if nums[i] == mini:
                min_idx = i 
            if nums[i] == maxi:
                max_idx = i
            
        #left and right are needed becoz we can't assume that the min_idx will be before the max_idx
        left = min(min_idx , max_idx)
        right = max(min_idx , max_idx) #baad wala element 


        return min(
            right +1 , #right tak delete left -> right 
            n - left , #n is from 1 so no need +1 becoz no need of 0 indexing wala 
            (left +1) + ( n - right ) #0 to left and right to n 
        )
        

            