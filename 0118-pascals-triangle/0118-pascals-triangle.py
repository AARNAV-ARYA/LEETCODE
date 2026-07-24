class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        ans = []

        for i in range(numRows):
            row = [1] * (i+1) #i=2.  -> 1,1,1 the middle 1 will be changed only row[1] 

            for j in range(1,i):#middle element place calculation
                row[j] = ans[i-1][j-1] +ans[i-1][j]# middle place element changed here

            ans.append(row)
        return ans

        