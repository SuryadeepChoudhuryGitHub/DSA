class Solution(object):
    def isAcronym(self, words, s):
        first = ""
        for i in words:
            first = first + i[0]
        if s == first:
            return True
        else:
            return False
        