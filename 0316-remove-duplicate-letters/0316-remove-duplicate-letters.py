class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last = {} # this should be dict not a array 

        for i, ch in enumerate(s):
            last[ch] = i #keeping the position of the character when it appeared last 

        
        seen = set()
        stack = []

        for i, ch in enumerate(s):
            if ch in seen:
                continue

            while stack and stack[-1] > ch and last[stack[-1]] > i: #last[stack[-1]] means the top element position lastly so that it can be removed or not     
                seen.remove(stack.pop())

            seen.add(ch)
            stack.append(ch)

        return "".join(stack)