class Solution:
    def rob(self, nums: List[int]) -> int:
    
        if len(nums) == 1:
            return nums[0]

        def helper(start, end):
            r1, r2 = 0, 0

            for i in range(start, end, -1):
                tmp = max(nums[i] + r2, r1)
                r2 = r1
                r1 = tmp

            return r1

        n = len(nums)
        skip_first = helper(n-1, 0)    # indexes n-1 down to 1
        skip_last = helper(n-2, -1)    # indexes n-2 down to 0

        return max(skip_first, skip_last)