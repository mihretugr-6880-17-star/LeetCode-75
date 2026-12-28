# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        def guessNumber(self, n: int) -> int:
            if n == 1:
                return 1

        low = 1
        high = n

        while low <= high:
            mid = (low + high) // 2
            hint = guess(mid)

            if hint == 0:
                return mid
            elif hint == -1:      
                high = mid - 1
            else:
                low = mid + 1

        return -1