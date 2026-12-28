class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0

        if n == 1 or n == 2:
            return 1

        T1 = 0
        T2 = 1
        T3 = 1

        for i in range(3, n + 1):
            next_number = T1 + T2 + T3
            T1 = T2
            T2 = T3
            T3 = next_number

        return T3