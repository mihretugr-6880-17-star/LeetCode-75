class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        if not rooms:
            return True

        if len(rooms) == 1:
            return True
        
        if not rooms[0]:
            return False

        visited = set([0])
        to_visit = [0]

        while to_visit:
            room = to_visit.pop()

            for key in rooms[room]:
                if key not in visited:
                    visited.add(key)
                    to_visit.append(key)

        return len(visited) == len(rooms)