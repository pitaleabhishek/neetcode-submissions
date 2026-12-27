class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        
        x, y, z = 1, 0, 0

        for i in range(n-1):
            tmp1 = x
            tmp2 = y

            x = x + y + z

            z = tmp2
            y = tmp1

        return x