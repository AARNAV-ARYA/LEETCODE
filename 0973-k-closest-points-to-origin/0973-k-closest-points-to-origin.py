class Solution(object):
    def kClosest(self, points, k):
        """
        :type points: List[List[int]]
        :type k: int
        :rtype: List[List[int]]
        """
        heap =[]

        for x, y in points:
            dist = x*x + y*y
            heapq.heappush(heap, (dist , [x, y]))


        ans = []
        for _ in range(k):
            val , final = heapq.heappop(heap)
            ans.append(final)

        return ans 

        
                
                