class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        if not isConnected:
            return 0

        n = len(isConnected)

        if n == 1:
            return 1

        visited = set()
        provinces = 0

        for start in range(n):   
            if start not in visited:
                provinces = provinces + 1
                visited.add(start)
                to_visit = [start]
                
                while to_visit:
                    city = to_visit.pop()

                    for other in range(n):
                        if isConnected[city][other] == 1 and other not in visited:
                            visited.add(other)
                            to_visit.append(other)

        return provinces