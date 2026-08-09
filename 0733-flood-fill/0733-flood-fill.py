class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        rows , cols = len(image) , len(image[0])
        old_color = image[sr][sc] # stores the initial value of the index we will change at the start 
        
        if old_color == color: # there is no need to change the same colour , work already done 
            return image

        def dfs(r , c):
            if (
                r < 0 or r >= rows or 
                c < 0 or c >= cols or  image[r][c] != old_color
            ):return 

            image[r][c] = color

            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

            
        dfs(sr,sc)
                    

        return image