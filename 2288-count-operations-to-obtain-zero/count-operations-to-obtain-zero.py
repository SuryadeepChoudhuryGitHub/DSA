class Solution(object):
    def countOperations(self, num1, num2):
        count = 0
        while True:
            if num1 >= num2 and num1 != 0 and num2 != 0:
                num1 = num1 - num2
                count = count + 1
            elif num1 == 0 or num2 == 0:
                break
            else:
                num2 = num2 - num1
                count = count + 1

        return count
            

        
        