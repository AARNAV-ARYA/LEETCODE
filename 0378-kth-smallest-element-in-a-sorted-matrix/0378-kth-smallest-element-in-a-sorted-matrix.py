class Solution(object):
    def kthSmallest(self, matrix, k):
        """
        :type matrix: List[List[int]]
        :type k: int
        :rtype: int
        """
        row = len(matrix) # matrix 
        cols = len(matrix[0])

        heap = []

        for r in range(row):
            heap.append((matrix[r][0] , r , 0))

        heapq.heapify(heap)

        for _ in range(k - 1):

            val , row ,col = heapq.heappop(heap) # tricky -> value goes into the val 


            if col + 1 < cols:
                heapq.heappush(heap , (matrix[row][col+1] , row , col+1)) # mistake dont use [] everywhere like [col +1]

        return heap[0][0] # mistake here not using 2 0 