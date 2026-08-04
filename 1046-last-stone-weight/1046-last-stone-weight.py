class Solution(object):
    def lastStoneWeight(self, stones):
        """
        :type stones: List[int]
        :rtype: int
        """
        heap = [-stone for stone in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            
            x = -heapq.heappop(heap) #largest
            y = -heapq.heappop(heap) #second largest

            diff = x - y

            if diff > 0:
                heapq.heappush(heap , -diff)

        return -heap[0] if heap else 0

