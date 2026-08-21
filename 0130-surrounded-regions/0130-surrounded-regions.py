class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        if not board:
            return
        m , n = len(board) , len(board[0])
        visited = set()
        def dfs(r , c):
            if(
                r < 0 or r >= m or 
                c <0 or c >= n or 
                board[r][c] != 'O'
                or (r,c) in visited

            ):
                return 

            visited.add((r,c))

            dfs(r+1 , c)
            dfs(r-1 , c)
            dfs(r , c+1)
            dfs(r , c-1)

        #top
        for j in range(n):
            if board[0][j] == 'O':
                dfs(0 , j)
        #bottom
            if board[m-1][j] == 'O':
                dfs(m-1 , j)

        #left
        for i in range(m):
            if board[i][0] == 'O':
                dfs(i, 0)
        #right
            if board[i][n-1] == 'O':
                dfs(i, n-1)

        for r in range(m):
            for c in range(n):
                if board[r][c] == 'O' and (r,c) not in visited:
                    board[r][c] = 'X'


        