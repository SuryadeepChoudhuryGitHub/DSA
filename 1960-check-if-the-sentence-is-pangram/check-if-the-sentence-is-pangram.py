class Solution(object):
    def checkIfPangram(self, sentence):
        letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

        count = 0
        for i in letters:
            if i in sentence:
                count += 1
            else:
                continue

        if count == len(letters):
            return True
        else:
            return False

        # OR

        # if len(list(set(sentence))) == 26:
        #     return True
        # else:
        #     return False
        