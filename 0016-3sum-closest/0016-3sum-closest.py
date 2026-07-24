class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:

        closest = nums[0] + nums[1] + nums[2]
        nums.sort()
        for i in range(len(nums)-2): #if -1 then left and right only will be there no nums[i] as 2 only in range so -2 so 3could be 
            left = i+1
            right = len(nums) -1

            while left < right:
                curr = nums[i] + nums[left] + nums[right]

                if abs(target - curr) < abs(target - closest):
                    closest = curr

                if curr < target:
                    left +=1 
                elif curr > target:
                    right -=1

                else:
                    return curr
        return closest