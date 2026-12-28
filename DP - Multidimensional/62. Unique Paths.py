class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m <= 0 or n <= 0:
            return 0

        if m == 1 or n == 1:
            return 1

        paths = [1] * n

        for i in range(1, m):            
            for j in range(1, n):
                paths[j] = paths[j] + paths[j - 1]

        return paths[-1]