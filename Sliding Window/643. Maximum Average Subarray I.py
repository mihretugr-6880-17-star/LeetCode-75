class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        if not nums or k <= 0 or k > len (nums):
            return 0.0

        current_sum = sum(nums[:k])
        max_sum = current_sum

        for i in range(k, len(nums)):
            current_sum = current_sum + nums[i] - nums[i - k]

            if current_sum >= max_sum:
                max_sum = current_sum

        return max_sum / k
