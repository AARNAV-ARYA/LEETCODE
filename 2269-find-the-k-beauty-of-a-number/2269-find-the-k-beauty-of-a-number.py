class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        a = 0
        count = 0
        arr = str(num)
        for i in range(len(arr)-k+1):
            a = int(arr[i:k+i])
            if a!= 0 and num % a == 0 :
                count += 1
        return count