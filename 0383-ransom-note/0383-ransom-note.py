class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq = Counter(magazine)

        for x in ransomNote:
            if freq[x]>0:
                freq[x] -=1

            else:
                return False
        return True