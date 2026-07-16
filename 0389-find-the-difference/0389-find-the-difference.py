class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        freq = Counter(s)
        freq1 = Counter(t)

        for x in t:
            if freq[x] == freq1[x]:
                continue
            else:
                return x
        