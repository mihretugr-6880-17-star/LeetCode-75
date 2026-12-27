class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        if len(nums) == 1:
            return nums[0]
        
        if k == 1:
            return max(nums)
        if k == len(nums):
            return min(nums)

        top_k = []

        for num in nums:
            heapq.heappush(top_k, num)
         
            if len(top_k) > k:
                heapq.heappop(top_k)

        return top_k[0]