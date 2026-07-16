class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        i , j = 0 , len(s) -1
        arr = list(s)

        while i<=j:
            if not arr[i].isalpha():
                i +=1 
            elif not arr[j].isalpha():
                j -=1

            else:
                 
                arr[i],arr[j] = arr[j],arr[i]
                i += 1
                j -= 1
            
        return "".join(arr)

