class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        if len(cost) == 2:
            return min(cost[0], cost[1])

        two_back = 0
        one_back = 0

        for step in range(2, len(cost) + 1):
            from_one = one_back + cost[step - 1]
            from_two = two_back + cost[step - 2]
            next_cost = min(from_one, from_two)
            two_back = one_back
            one_back = next_cost

        return one_back