class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        if len(nums) <= 1:
            return 0

        first_num = 0
        zeros = 0
        max_length = 0
        last_num = 0

        while last_num <  len(nums):
            if nums[last_num] == 0:
                zeros += 1

            while zeros > 1:
                if nums[first_num] == 0:
                    zeros -= 1
                first_num += 1

            window_length = last_num - first_num
            max_length = max(max_length, window_length)
            last_num += 1
        
        return max_length