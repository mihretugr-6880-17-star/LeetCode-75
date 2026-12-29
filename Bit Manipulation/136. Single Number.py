class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        if not nums:
            return 0

        if len(nums) == 1:
            return nums[0]

        single = 0

        for num in nums:
            single = single ^ num

        return single