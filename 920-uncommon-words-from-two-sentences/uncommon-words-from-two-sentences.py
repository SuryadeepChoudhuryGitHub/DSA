class Solution(object):
    def uncommonFromSentences(self, s1, s2):
        list1 = s1.split(" ")
        list2 = s2.split(" ")
        output = []
        for i in list1:
            if i not in list2 and list1.count(i) == 1:
                output.append(i)

        for j in list2:
            if j not in list1 and list2.count(j) == 1:
                output.append(j)

        return output
        