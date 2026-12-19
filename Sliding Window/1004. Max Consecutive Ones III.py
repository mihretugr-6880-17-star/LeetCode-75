class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        if not nums or k < 0:
            return 0
        
        if k >= len(nums):
            return len(nums)

        start_num = 0
        zeros = 0
        max_length = 0
        end_num = 0

        while end_num < len(nums):
            if nums[end_num] == 0:
                zeros += 1

            while zeros > k:
                if nums[start_num] == 0:
                    zeros -= 1
                start_num += 1

            num_length = end_num - start_num + 1

            max_length = max(max_length, num_length)
            end_num += 1

        return max_length