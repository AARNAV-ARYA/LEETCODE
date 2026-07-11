class Solution:
    def kWeakestRows(self, mat: List[List[int]], k: int) -> List[int]:
        arr = []

        for i , rows in enumerate(mat):
            arr.append((rows.count(1), i))

        arr.sort()

        return [index for _, index in arr[:k]]