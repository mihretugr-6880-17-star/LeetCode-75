class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        if not nums:
            return []

        n = len(nums)
        answer = [1] * n

        product1 = 1
        for i in range(n):
            answer[i] = product1
            product1 *= nums[i]

        product2 = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= product2
            product2 *= nums[i]

        return answer