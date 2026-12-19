class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        if not nums:
            return -1
        
        total_sum = sum(nums)
        sum_on_left = 0

        for i in range(len(nums)):
            sum_on_right = total_sum - sum_on_left - nums[i]

            if sum_on_left == sum_on_right:
                return i

            sum_on_left += nums[i]

        return -1