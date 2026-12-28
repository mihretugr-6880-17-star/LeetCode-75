class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        if not piles:
            return 0

        if len(piles) == 1:
            return (piles[0] + h - 1) // h

        if len(piles) == h:
            return max(piles)

        if sum(piles) <= h:
            return 1

        low = 1
        high = max(piles)
        fastest = high

        while low <= high:
            speed = (low + high) // 2
            hours = 0

            for i in piles:
                hours = hours + (i + speed - 1) // speed

            if hours <= h:
                fastest = speed
                high = speed - 1
            else:
                low = speed + 1

        return fastest