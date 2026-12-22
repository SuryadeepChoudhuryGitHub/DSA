class Solution(object):
    def stringMatching(self, words):
        output = []
        for i in words:
            count = 0
            for j in range(0, len(words)):
                if i in words[j]:
                    count = count + 1
                else:
                    continue
            if count > 1:
                output.append(i)
            else:
                continue

        return output
        