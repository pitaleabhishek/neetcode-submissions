class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        
        x, y, z = 1, 0, 0

        for i in range(n-1):
            temp = x
            x = x + y + z
            z = y
            y = temp

        return x