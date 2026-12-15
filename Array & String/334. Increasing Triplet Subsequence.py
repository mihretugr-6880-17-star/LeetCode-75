class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        if len(nums) < 3:
            return False

        digit1 = float('inf')
        digit2 = float('inf')

        for i in nums:
            if i <= digit1:
                digit1 = i

            elif i <= digit2:
                digit2 = i

            else:
                return True
        
        return False