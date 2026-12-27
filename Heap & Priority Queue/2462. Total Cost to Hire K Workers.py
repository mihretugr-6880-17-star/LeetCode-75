class Solution:
    def totalCost(self, costs: list[int], k: int, candidates: int) -> int:
        if not costs or k <= 0:
            return 0
       
        if k == len(costs):
            return sum(costs)

        left_heap = []
        right_heap = []
        left = 0
        right = len(costs) - 1
        total_cost = 0

        for i in range(k):           
            while len(left_heap) < candidates and left <= right:
                heapq.heappush(left_heap, costs[left])
                left = left + 1
           
            while len(right_heap) < candidates and left <= right:
                heapq.heappush(right_heap, costs[right])
                right = right - 1
           
            if not right_heap:
                total_cost = total_cost + heapq.heappop(left_heap)
            elif not left_heap:
                total_cost = total_cost + heapq.heappop(right_heap)
            elif left_heap[0] <= right_heap[0]:
                total_cost = total_cost + heapq.heappop(left_heap)
            else:
                total_cost = total_cost + heapq.heappop(right_heap)

        return total_cost