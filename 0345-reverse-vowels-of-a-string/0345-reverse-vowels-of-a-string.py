class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        arr = list(s)

        i , j = 0, len(s) -1
        while i < j:
            if arr[i] in vowels and arr[j] in vowels :
                arr[i] ,arr[j] = arr[j] , arr[i]
                i += 1
                j -= 1
            elif arr[j] not in vowels:
                j -= 1
            else:
                i += 1
            

        return "".join(arr)