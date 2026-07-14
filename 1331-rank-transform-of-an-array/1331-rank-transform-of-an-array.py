class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        rank = {}
        curr_pos = 1

        for num in sorted(arr):
            if num not in rank:
                rank[num] = curr_pos
                curr_pos += 1

        output = []

        for x in arr:
            output.append(rank[x])

        return output
        


