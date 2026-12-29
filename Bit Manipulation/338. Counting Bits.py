class Solution:
    def countBits(self, n: int) -> list[int]:
        if n < 0:
            return []

        if n == 0:
            return [0]

        if n == 1:
            return [0, 1]

        ones = [0] * (n + 1)
        ones[1] = 1

        for i in range(2, n + 1):
            half = i // 2
            last_bit = i % 2
            ones[i] = ones[half] + last_bit

        return ones