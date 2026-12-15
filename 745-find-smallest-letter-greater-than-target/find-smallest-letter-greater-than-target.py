class Solution(object):
    def nextGreatestLetter(self, letters, target):
        allLetters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h',
        'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
        't', 'u', 'v', 'w', 'x', 'y', 'z']

        more = []
        indexes = []
        for i in letters:
            if allLetters.index(target) < allLetters.index(i):
                more.append(i)
            else:
                continue

        for j in more:
            indexes.append(allLetters.index(j))

        if len(indexes) == 0:
            return letters[0]
        else:
            return more[indexes.index(min(indexes))]
        