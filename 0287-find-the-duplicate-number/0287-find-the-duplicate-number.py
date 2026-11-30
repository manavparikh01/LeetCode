class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        numssorted = sorted(nums)
        for i in range(0, len(numssorted) - 1):
            if numssorted[i] == numssorted[i+1]:
                return numssorted[i]