class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        if n <= 1:
            return 0

        if not connections:
            return 0
       
        neighbors = []
        for i in range(n):
            neighbors.append([])

        for a, b in connections:
            neighbors[a].append((b, 1))
            neighbors[b].append((a, 0))

        visited = set([0])
        to_visit = [0]
        flips = 0

        while to_visit:
            city = to_visit.pop()

            for next_city, needs_flip in neighbors[city]:
                if next_city not in visited:
                    visited.add(next_city)
                    to_visit.append(next_city)
                    flips = flips + needs_flip

        return flips