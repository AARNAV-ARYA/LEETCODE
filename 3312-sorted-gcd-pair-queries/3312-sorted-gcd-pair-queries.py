class Solution:
    def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:

        mx = max(nums)

        freq = [0] * (mx + 1)

        for num in nums:
            freq[num] += 1

        exact = [0] * (mx + 1)

        for g in range(mx , 0 , -1):

            count = 0 

            for multiple in range(g , mx+1 , g):
                count += freq[multiple]

            pairs = count * (count - 1) // 2

            for multiple in range( 2*g , mx+1 , g):
                pairs -= exact[multiple] #some of the larger muliples are already computed like in 2 -exact[4]i.e 0 


            exact[g] = pairs

        prefix, gcd_value = [] , []

        running = 0

        for g in range(1, mx+1):
            if exact[g]:
                running += exact[g]
                prefix.append(running)
                gcd_value.append(g)


        ans  = []

        for q in queries:
            ids = bisect_right(prefix, q)
            ans.append(gcd_value[ids])
        return ans 


        