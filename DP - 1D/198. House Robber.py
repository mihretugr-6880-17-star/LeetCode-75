class Solution:
    def rob(self, nums: list[int]) -> int:
        if not nums:
            return 0

        if len(nums) == 1:
            return nums[0]

        if len(nums) == 2:
            return max(nums[0], nums[1])

        two_houses_back = 0
        one_house_back = 0

        for i in nums:
            rob_now = two_houses_back + i
            skip_now = one_house_back
            best = max(rob_now, skip_now)
            two_houses_back = one_house_back
            one_house_back = best

        return one_house_back