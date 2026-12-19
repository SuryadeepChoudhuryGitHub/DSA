class Solution(object):
    def canMakeArithmeticProgression(self, arr):
        arr.sort(reverse = True)
        new = []
        for i in range(1, len(arr)):
            new.append(arr[i] - arr[i-1])
        new1 = list(set(new))
        if len(new1) == 1:
            return True
        else:
            return False
            
        