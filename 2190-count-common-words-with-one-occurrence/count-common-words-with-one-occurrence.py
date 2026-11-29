class Solution(object):
    def countWords(self, words1, words2):
        set1 = set(words1)
        set2 = set(words2)

        new = list(set1.intersection(set2))
        new1 = []
        for i in new:
            if words1.count(i) == 1 and words2.count(i) == 1:
                new1.append(i)
            else:
                continue

        return len(new1)
        