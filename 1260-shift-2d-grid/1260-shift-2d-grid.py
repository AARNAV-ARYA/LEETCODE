class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        rows = len(grid)
        col = len(grid[0])
        total = col * rows

        k = k% total 

        ans = [[0]*col for _ in range(rows)]

        for r in range(rows):
            for c in range(col):
                index = r * col + c
                new_index = (index + k ) % total

                new_row = new_index // col
                new_col = new_index % col

                ans[new_row][new_col] = grid[r][c]
        return ans 

                