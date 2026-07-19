class Solution:
    def addDigits(self, num: int) -> int:
        while num > 9:
            
            add = 0


            while num > 0:
                digits = num % 10
                add += digits
                num //= 10

            num = add 

        return num
