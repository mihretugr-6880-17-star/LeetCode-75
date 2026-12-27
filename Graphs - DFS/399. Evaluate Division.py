class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        if not equations or not queries:
            return [-1.0] * len(queries)

        neighbors = {}

        for i in range(len(equations)):
            a = equations[i][0]
            b = equations[i][1]
            val = values[i]

            if a not in neighbors:
                neighbors[a] = []
            if b not in neighbors:
                neighbors[b] = []

            neighbors[a].append((b, val))
            neighbors[b].append((a, 1.0 / val))

        answers = []

        for start, end in queries:
            if start not in neighbors or end not in neighbors:
                answers.append(-1.0)
                continue

            if start == end:
                answers.append(1.0)
                continue

            visited = set([start])
            to_visit = [(start, 1.0)]
            result = -1.0

            while to_visit:
                current, total = to_visit.pop()

                if current == end:
                    result = total
                    break

                for next_node, factor in neighbors[current]:
                    if next_node not in visited:
                        visited.add(next_node)
                        to_visit.append((next_node, total * factor))

            answers.append(result)

        return answers