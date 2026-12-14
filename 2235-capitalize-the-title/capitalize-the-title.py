class Solution(object):
    def capitalizeTitle(self, title):
        letters = title.split(" ")
        ouput = ""

        for i in letters:
            if len(i) > 2:
                ouput = ouput + i.capitalize() + " "
            if len(i) <= 2:
                ouput = ouput + i.lower() + " "
        return ouput[0:len(ouput) -1]
        