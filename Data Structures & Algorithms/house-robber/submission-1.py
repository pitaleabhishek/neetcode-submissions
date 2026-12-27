class Solution:
    def rob(self, nums: List[int]) -> int:
        r1, r2 = 0, 0

        for i in range(len(nums)):
            tmp = max(nums[i]+r2, r1)
            r2 = r1

            r1 = tmp

        return tmp