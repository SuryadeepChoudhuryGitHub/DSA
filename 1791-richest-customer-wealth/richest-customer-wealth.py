class Solution(object):
    def maximumWealth(self, accounts):
        wealth = []
        for i in accounts:
            sum = 0
            for j in i:
                sum = sum + j
            wealth.append(sum)

        return max(wealth)
        