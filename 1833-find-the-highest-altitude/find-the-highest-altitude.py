class Solution(object):
    def largestAltitude(self, gain):
        current = 0 # stores the current pasition
        pos = []
        pos.append(current)
        for i in range(0, len(gain)):
            current = current + gain[i]
            pos.append(current)
        
        return max(pos)
        