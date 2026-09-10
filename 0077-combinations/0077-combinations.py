class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        
        curr , ans = [] , []

        def dfs(i):
            if len(curr) == k:
                ans.append(curr[:])

            for j in range(i,n+1):
                curr.append(j)

                dfs(j+1)

                curr.pop()
        dfs(1)

        return ans 
