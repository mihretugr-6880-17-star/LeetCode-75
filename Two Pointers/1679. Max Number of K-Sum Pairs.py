class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        if len(nums) < 2:
            return 0

        nums.sort()

        num1 = 0
        num2 = len(nums) - 1
        num_of_operations = 0

        while num1 < num2:
            final_sum = nums[num1] + nums[num2]

            if final_sum == k:
                num_of_operations += 1
                num1 += 1
                num2 -= 1
            elif final_sum < k:
                num1 += 1
            else: 
                num2 -= 1

        return num_of_operations