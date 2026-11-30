from math import inf

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = -inf
        currSum = 0
        for num in nums:
            if num + currSum < 0:
                currSum = 0
                maxSum = max(maxSum, num)
                continue
            else:
                currSum = currSum + num
                maxSum = max(maxSum, currSum)
        return maxSum