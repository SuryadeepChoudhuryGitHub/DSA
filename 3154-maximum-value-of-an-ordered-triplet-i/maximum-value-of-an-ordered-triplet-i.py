class Solution(object):
    def maximumTripletValue(self, nums):
        order = []
        for i in range(0, len(nums)-2):
            for j in range(i+1, len(nums)):
                for k in range(j+1, len(nums)):
                    triplet = 0
                    triplet = (nums[i] - nums[j]) * nums[k]
                    order.append(triplet)
        if max(order) < 0:
            return 0
        else:
            return max(order)
        