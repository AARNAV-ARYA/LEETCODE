class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq = Counter(magazine)

        for x in ransomNote:
            if x in magazine and freq[x] >= 1:
                freq[x] -=1

            else:
                return False
        return True