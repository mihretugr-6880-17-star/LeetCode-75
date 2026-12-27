class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        if not nums1 or not nums2 or k <= 0:
            return 0

        if k == len(nums1):
            return sum(nums1) * min(nums2)

        pairs = []
        for i in range(len(nums1)):
            pairs.append((nums2[i], nums1[i]))
        pairs.sort(reverse=True)

        chosen = []
        current_sum = 0
        best_score = 0

        for num2, num1 in pairs:
            heapq.heappush(chosen, num1)
            current_sum = current_sum + num1

            if len(chosen) > k:
                smallest = heapq.heappop(chosen)
                current_sum = current_sum - smallest

            if len(chosen) == k:
                score = current_sum * num2
                best_score = max(best_score, score)

        return best_score