class Solution(object):
    def maxContainers(self, n, w, maxWeight):
        space = n**2
        if space *w > maxWeight:
            return maxWeight/w
        elif space * w <= maxWeight:
            return space
        