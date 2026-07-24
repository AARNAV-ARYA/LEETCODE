class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        freq = Counter(arr)

        seen = set()

        for x in freq.values():
            if x in seen:
                return False 
            else:
                seen.add(x)
        return True 