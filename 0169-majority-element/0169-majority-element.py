class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majority , count = 0 , 0
        for x in nums:
            if count == 0:
                majority = x

            if majority == x:
                count +=1
            else:
                count -=1
        return majority