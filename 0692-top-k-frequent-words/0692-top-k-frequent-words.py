class Solution(object):
    def topKFrequent(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[str]
        """
        freq = Counter(words)

        heap = []

        for word , count in freq.items():
            heapq.heappush(heap , (-count , word))

            
        ans = []

        for _ in range(k):
            count , word = heapq.heappop(heap)

            ans.append(word)

        return ans