class Solution:
    def minimumPushes(self, word: str) -> int:
        ans = 0
        freq = Counter(word)
        freqs = sorted(freq.values() , reverse = True)

        for i in range(len(set(word))):
            ans += freqs[i] * ((i // 8 )+1)
        return ans