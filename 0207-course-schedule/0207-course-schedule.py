class Solution:
    def canFinish(self, num: int, grid : List[List[int]]) -> bool:
        premap = {i : [] for i in range(num)} # making a list which no needs what 0:[] 1:[] 2:[] till the num

        for crs , pre in grid:
            premap[crs].append(pre) # now appending which no has which no dependency 
            #[crs is the element and pre is the dependency]  -> [crs:pre]

        visited = set() # making a visited set to see the cycle 

        def dfs(crs):

            if crs in visited: #if encounted a cycle then return false immediately 
                return False

            if premap[crs] == []: # like if an element is independent with no dependency 
                return True 


            visited.add(crs) # if it is neither in visited nor independent  

            #running the dfs to check for a cycle through recusion like
            #[2,1] dfs(2) -> dfs(1) 2 needs 1 
            # [1,0] dfs(1) ->dfs(0) 1 needs 0 this will be check below using dfs 
            for pre in premap[crs]:  
                if not dfs(pre):
                    return False
            
            #now if like dfs(0) where 0 is there with no dependency checked and no cycle so remove then df(1) 1 is removed then dfs(2) 2 is removed all checked and removed becuse no cycle 

            # backtracking here 
            visited.remove(crs)
            premap[crs] = [] # for 0 -> when removed  =[] empty element so directly if premap[crs] == [] will return true
            return True 

        # we can't just do return dfs(crs) beacuse for 0 -> num-1 there are many elements and every element has own true or false 
        # we if all are true and no cycle then only true or else for eg 0 has cycle with 2 found then false then ans becomes False 
        #checking for every crs 
        for crs in range(num):
            if not dfs(crs):
                return False
        return True  