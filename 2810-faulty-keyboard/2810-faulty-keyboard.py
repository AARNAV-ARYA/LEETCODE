class Solution:
    def finalString(self, s: str) -> str:
        arr = []

        for x in s:
            if x == 'i':
                arr.reverse()
            else:
                arr.append(x)

        return "".join(arr)