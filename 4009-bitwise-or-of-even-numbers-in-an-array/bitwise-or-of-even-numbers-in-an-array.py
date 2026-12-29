class Solution(object):
    def evenNumberBitwiseORs(self, nums):
        even = []
        for i in nums:
            if i%2 ==0:
                even.append(i)
            else:
                continue
        output = 0
        for j in range(1, len(even)):
            output = output | (even[j-1] | even[j])
        if len(even) == 1:
            return even[0] | 0
        elif len(even) ==0:
            return 0
        else:
            return output

        