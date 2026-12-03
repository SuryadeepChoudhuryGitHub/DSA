class Solution(object):
    def addToArrayForm(self, num, k):
        new = ""
        for i in num:
            new = new + str(i)
        new1 = str(int(new) + k)
        out = []
        for i in new1:
            out.append(int(i))
        return out
        