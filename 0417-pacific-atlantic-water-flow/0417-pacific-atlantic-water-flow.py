class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        m, n  = len(heights) , len(heights[0])

        #for the pacific ocean part
        p_que = deque()
        p_seen = set()

        #for the atlantic ocean part 
        q_que = deque()
        q_seen = set()

        #for the part of the outer edges of the atlantic and the pacific ocean 
        for i in range(n):
            p_que.append((0,i))
            p_seen.add((0,i))

        for j in range(1 ,m):
            p_que.append((j, 0))
            p_seen.add((j, 0))

        for i in range(m):
            q_que.append((i,n-1))
            q_seen.add((i,n-1))

        for j in range(n-1):
            q_que.append((m-1 , j))
            q_seen.add((m-1 , j))


        def both(que,seen):
            
            while que:
                i, j = que.popleft()
                for dr , dc in [(0,1) , (0,-1) , (-1, 0) , (1, 0)]:
                    r , c = i+dr , j+dc
                    if 0 <= r < m and 0<= c < n and heights[r][c] >= heights[i][j] and (r, c) not in seen :
                        seen.add((r,c))
                        que.append((r,c))

        #here we are passing the values as parameters to "both" named function, named both bcoz of water should be in both pacific and atlantic 
        both(p_que, p_seen) 
        both(q_que ,q_seen)

        return list(p_seen.intersection(q_seen)) #means the indexes where the water is going onto the pacific as well as the atlantic ocean 

            

        