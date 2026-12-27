from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        # Edge case: empty grid
        if not grid or not grid[0]:
            return 0

        rows = len(grid)
        columns = len(grid[0])

        rotten = deque()
        visited = set()
        fresh_count = 0

        # Find every starting rotten orange and count all fresh ones
        for row in range(rows):
            for column in range(columns):
                if grid[row][column] == 2:
                    rotten.append((row, column))
                    visited.add((row, column))
                elif grid[row][column] == 1:
                    fresh_count = fresh_count + 1

        # Edge case: no fresh oranges at all -> 0 minutes
        if fresh_count == 0:
            return 0

        # Edge case: fresh oranges exist, but nothing rotten to spread -> impossible
        if not rotten:
            return -1

        minutes = 0
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # Spread the rot one minute at a time
        while rotten and fresh_count > 0:
            minutes = minutes + 1

            for _ in range(len(rotten)):
                row, column = rotten.popleft()

                for row_direction, column_direction in directions:
                    new_row = row + row_direction
                    new_column = column + column_direction

                    if 0 <= new_row < rows and 0 <= new_column < columns and grid[new_row][new_column] == 1 and (new_row, new_column) not in visited:
                        visited.add((new_row, new_column))
                        fresh_count = fresh_count - 1
                        rotten.append((new_row, new_column))

        if fresh_count == 0:
            return minutes
        else:
            return -1