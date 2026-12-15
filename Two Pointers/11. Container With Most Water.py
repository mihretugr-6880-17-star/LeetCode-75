class Solution:
    def maxArea(self, height: list[int]) -> int:
        if len(height) < 2:
            return 0

        line1 = 0
        line2 = len(height) - 1
        max_water = 0

        while line1 < line2:
            width = line2 - line1
            current_height = min(height[line1], height[line2])
            current_water = width * current_height

            if current_water > max_water:
                max_water = current_water
            
            if height[line1] < height[line2]:
                line1 += 1
            else:
                line2 -= 1

        return max_water