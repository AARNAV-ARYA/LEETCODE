class Solution:
    def reverseWords(self, s: str) -> str:
        arr = []
        words = s.split()
        for x in words:

            arr.append(x[::-1])

        return " ".join(arr)