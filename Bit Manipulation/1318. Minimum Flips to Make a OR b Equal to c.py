class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        if (a | b) == c:
            return 0

        flips = 0

        while a > 0 or b > 0 or c > 0:
            bit_a = a % 2
            bit_b = b % 2
            bit_c = c % 2

            if bit_c == 0:
                if bit_a == 1:
                    flips += 1
                    
                if bit_b == 1:
                    flips += 1
            else:
                if bit_a == 0 and bit_b == 0:
                    flips += 1

            a = a // 2
            b = b // 2
            c = c // 2

        return flips