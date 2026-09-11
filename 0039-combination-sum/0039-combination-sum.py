class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        

        ans , curr = [] , []

        def dfs(i , total):

            if total == target :
                ans.append(curr[:])
                return #imp otherwise all other combinations would also be added 

            if total > target:
                return #where the i would increase 

            

            for j in range(i ,len(candidates)): #becoz we are sting from i so like if 2,2,3 is 7 then 2,3,2 can never be because once 2 is gone it is gone forever becoz j is now starting from 3 
                curr.append(candidates[j])

                dfs(j , total + candidates[j])

                curr.pop()

        dfs(0,0)
        return ans 


            
