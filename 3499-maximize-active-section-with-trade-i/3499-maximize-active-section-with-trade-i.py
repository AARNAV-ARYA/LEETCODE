class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        t = "1" + s + "1"

        # Count current active sections (1s) in the original string
        ones = s.count("1")

        # Run-length encoding
        runs = []
        i = 0
        while i < len(t):
            j = i
            while j < len(t) and t[j] == t[i]:
                j += 1
            runs.append((t[i], j - i))
            i = j

        ans = ones

        # Look for: 0-run, 1-run, 0-run
        for k in range(1, len(runs) - 1):
            if (
                runs[k][0] == "1"
                and runs[k - 1][0] == "0"
                and runs[k + 1][0] == "0"
            ):
                gain = runs[k - 1][1] + runs[k + 1][1]
                ans = max(ans, ones + gain)

        return ans