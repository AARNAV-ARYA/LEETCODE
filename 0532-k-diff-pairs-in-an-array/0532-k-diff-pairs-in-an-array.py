class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        #sorting and 2 pointer approach 
        left = 0 
        right = 1
        ans = 0

        nums.sort()
        if k < 0:
            return 0 

        while right < len(nums):

            if left == right:
                right += 1
                continue

            diff = nums[right] - nums[left]

            if diff < k:
                right += 1
            
            elif diff > k:
                left +=1

            else:
                ans +=1
                left += 1
                right +=1

                while right < len(nums) and nums[right] == nums[right - 1]:
                    right += 1
                while left  < len(nums) and nums[left] == nums[left -1]:
                    left += 1

        return ans 