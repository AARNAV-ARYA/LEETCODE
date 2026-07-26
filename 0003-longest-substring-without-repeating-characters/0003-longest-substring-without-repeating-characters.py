class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        seen = set()
        maxi , left  =  0 ,0
        

        for right in range(len(s)):

            while s[right] in seen:
                seen.remove(s[left])
                left +=1

            seen.add(s[right])

            maxi = max(maxi , right - left +1)

        return maxi



