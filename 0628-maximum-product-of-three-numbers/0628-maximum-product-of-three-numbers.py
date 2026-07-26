class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        first = second  = third = float('-inf')
        smallest1  = smallest2 = float('inf')

        for x in nums:
            if x >= first:
                third = second
                second = first 
                first = x
            elif x>second:
                third = second
                second = x
            elif x>third:
                third = x

            if x<=smallest1:
                smallest2 = smallest1
                smallest1 = x
            elif x<smallest2:
                smallest2 = x

        return max(smallest1*smallest2*first , first* second* third)