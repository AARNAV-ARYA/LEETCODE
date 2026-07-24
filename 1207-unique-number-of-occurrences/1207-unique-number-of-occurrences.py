class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        freq = Counter(arr)

        seen = set()

        for x in set(arr):
            if freq[x] in seen:
                return False 
            else:
                seen.add(freq[x])
        return True 