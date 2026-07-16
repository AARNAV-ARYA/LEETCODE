class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        ans = 0

        def dfs(index, xor):
            nonlocal ans 
            if index == len(nums):
                ans += xor
                return 

            dfs(index+1, xor ^ nums[index])

            dfs(index +1, xor)

        dfs(0,0)
        return ans


