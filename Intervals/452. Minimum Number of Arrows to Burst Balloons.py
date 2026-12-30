class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:

        if not points:
            return 0

        if len(points) == 1:
            return 1

        if len(points) == 2:
            first, second = points
            if first[0] <= second[1] and second[0] <= first[1]:
                return 1
            return 2

        right_start = {}
        for start, end in points:
            if end not in right_start or start > right_start[end]:
                right_start[end] = start

        sorted_ends = sorted(right_start)

        arrows = 1
        current_end = sorted_ends[0]

        for end in sorted_ends:
            if right_start[end] > current_end:
                arrows += 1
                current_end = end

        return arrows