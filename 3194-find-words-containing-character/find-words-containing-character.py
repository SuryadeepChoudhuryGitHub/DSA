class Solution(object):
    def findWordsContaining(self, words, x):
        indexes = []
        for i in range(0, len(words)):
            if x in words[i]:
                indexes.append(i)
            else:
                continue

        return indexes


        