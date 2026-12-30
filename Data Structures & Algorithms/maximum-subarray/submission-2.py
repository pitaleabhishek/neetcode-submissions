class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currmax = nums[0]
        result = nums[0]

        for num in nums[1:]:
            prevmax = currmax #3, 
            currmax = max(prevmax + num, num) #3, 
            result = max(result, currmax)
        return result