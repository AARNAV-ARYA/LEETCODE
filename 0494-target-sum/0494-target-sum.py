class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        memo = {}
        def dfs(i , curr_sum):
            
            if i == len(nums):
                return curr_sum == target
            
            if (i , curr_sum) in memo:
                return memo[(i,curr_sum)]


            left = dfs(i+1, curr_sum + nums[i])

            right = dfs(i+1, curr_sum - nums[i])

            memo[(i ,curr_sum)] = left +right
            
            return left + right
        return dfs(0,0)
        