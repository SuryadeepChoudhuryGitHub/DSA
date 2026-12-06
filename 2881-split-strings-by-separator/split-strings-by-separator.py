class Solution(object):
    def splitWordsBySeparator(self, words, separator):
        temp = []
        for i in words:
            new = i.split(separator)
            for j in new:
                temp.append(j)
        output = []
        for j in temp:
            if j != "":
                output.append(j)
            
        return output