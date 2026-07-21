class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i,j = len(num1)-1 , len(num2)-1
        final = []
        carry =0

        while i >= 0 or j >= 0 or carry:
            if i< 0: # to check whether the string exists or not 
                digits1 = 0
            else:
                digits1 = ord(num1[i]) - ord('0')
                


            if j<0:
                digits2 = 0
            else:
                digits2 = ord(num2[j]) - ord('0')
            i -= 1
            j -= 1

            total = digits1 + digits2 + carry 

            carry = total // 10

            final.append(str(total%10)) #str is imp for that join in the end

        final = final[::-1]

        return "".join(final)



            