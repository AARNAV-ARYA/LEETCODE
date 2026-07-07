class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        seen = set()

        for i in range(len(s)-k+1): # -k+1 because ->k beacuse of the slicing and +1 because python excludes the last no
            seen.add(s[i:i+k])

        return len(seen) == (1<<k)
