class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        if not maze or not maze[0]:
            return -1

        rows = len(maze)
        columns = len(maze[0])

        if rows == 1 and columns == 1:
            return -1

        start_row, start_column = entrance
        visited = set([(start_row, start_column)])

        current = [(start_row, start_column)]
        step_count = 0
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while current:
            next_cells = []
            step_count = step_count + 1

            for row, column in current:
                for row_direction, column_direction in directions:
                    new_row = row + row_direction
                    new_column = column + column_direction

                    if 0 <= new_row < rows and 0 <= new_column < columns and maze[new_row][new_column] == '.' and (new_row, new_column) not in visited:

                        if new_row == 0 or new_row == rows - 1 or new_column == 0 or new_column == columns - 1:
                            return step_count

                        visited.add((new_row, new_column))
                        next_cells.append((new_row, new_column))

            current = next_cells

        return -1