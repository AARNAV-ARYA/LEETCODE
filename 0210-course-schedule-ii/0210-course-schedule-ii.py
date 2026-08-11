class Solution:
    def findOrder(self, nums: int, grid: List[List[int]]) -> List[int]:
        premap ={i : [] for i in range(nums)}
        for crs , pre in grid :
            premap[crs].append(pre)

        visited , cycle  = set() , set()

        output = []

        def dfs(crs):

            if crs in cycle:
                return False
            
            if crs in visited:
                return True

            cycle.add(crs)

            for pre in premap[crs]:
                if not dfs(pre):
                    return False

            cycle.remove(crs)
            visited.add(crs)
            output.append(crs)
            return True 


        for c in range(nums):
            if not dfs(c):
                return []

        return output