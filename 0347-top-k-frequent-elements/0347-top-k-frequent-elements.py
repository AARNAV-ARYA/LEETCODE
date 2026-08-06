class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        
        ans = []
        heap = []

        freq = Counter(nums)

        for num , count in freq.items(): # here items returns as key value 1:3 element 1 -> 3 times so num , freq
            heapq.heappush(heap , (count , num))


            if len(heap) > k:
                heapq.heappop(heap)

        for count , num in heap: # also we stored as count , num in  heap bcoz we want sorting on basis of count so here also same order of count , num 
            ans.append(num)

        return ans 


