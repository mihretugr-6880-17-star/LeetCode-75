class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        if not gain:
            return 0
        
        current_altitude = 0
        max_altitude = 0

        for change in gain:
            current_altitude += change

            max_altitude = max(max_altitude, current_altitude)
        
        return max_altitude