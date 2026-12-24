class Solution(object):
    def reverseWords(self, s):
        l = s.split(" ")
        out = ""
        for i in range(0, len(l)):
            if i == 0:
                out = out + l[i][::-1]
            else:
                out = out + " " + l[i][::-1]
        return out
        