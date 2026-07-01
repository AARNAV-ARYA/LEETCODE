class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:

        freq = Counter(nums)
        ans = 0

        if k < 0 :
            return 0

        for x in freq:
            if k == 0:
                
                if freq[x] >= 2:
                    ans += 1

            else:
                if x + k in freq:
                    ans += 1

        return ans
        # #sorting and 2 pointer approach 
        # left = 0 
        # right = 1
        # ans = 0

        # nums.sort()
        # if k < 0:
        #     return 0 

        # while right < len(nums):

        #     if left == right:
        #         right += 1
        #         continue

        #     diff = nums[right] - nums[left]

        #     if diff < k:
        #         right += 1
            
        #     elif diff > k:
        #         left +=1

        #     else:
        #         ans +=1
        #         left += 1
        #         right +=1

        #         while right < len(nums) and nums[right] == nums[right - 1]:
        #             right += 1
        #         while left  < len(nums) and nums[left] == nums[left -1]:
        #             left += 1

        # return ans 