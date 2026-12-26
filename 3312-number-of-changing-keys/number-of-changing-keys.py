class Solution(object):
    def countKeyChanges(self, s):
        new = list(s.lower())
        change = 0
        for i in range(1, len(new)):
            if new[i-1] == new[i]:
                continue
            else:
                change = change + 1

        return change

        
        