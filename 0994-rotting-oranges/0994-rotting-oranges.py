class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows , cols = len(grid) , len(grid[0])

        queue = deque()
        fresh = 0
        minutes = 0

        for r in range(rows): # run the loop for the whole grif
            for c in range(cols):
                if grid[r][c] == 2:  #find the no of rotten =2
                    queue.append((r,c))
                elif grid[r][c] == 1:  #find the no of fresh = 1
                    fresh += 1

        directions = [(1, 0) , (-1, 0) ,(0, 1) , (0, -1)]

        while queue and fresh > 0 :
            
            for _ in range(len(queue)):
                 
                r , c = queue.popleft()

                for dr , dc in directions:

                    nr , nc = dr +r , dc + c

                    if( # MAJOR MISTAKE HERE :dont use OR her use AND because we want that all the conditions must be full filled 
                        0 <= nr <rows and # if the nr , nc are in range and the oranges are fresh 
                        0 <= nc <cols and 
                        grid[nr][nc] == 1
                    ):

                        grid[nr][nc] = 2 #make the 1's fresh one the 2 the rotten one 
                        fresh -= 1
                        queue.append((nr,nc)) # append the current index into the queue because now it is also a rotten

            minutes +=1

        return minutes if fresh == 0 else -1

                



