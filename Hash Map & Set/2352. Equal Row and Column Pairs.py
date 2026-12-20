class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        if not grid or not grid[0]:
            return 0

        n = len(grid)
        count_rows = {}

        for row in grid:
            row_tuple = tuple(row)
            if row_tuple in count_rows:
                count_rows[row_tuple] += 1
            else:
                count_rows[row_tuple] = 1
        
        pairs = 0

        for column_index in range(n):
            column = []
            for row_index in range(n):
                column.append(grid[row_index][column_index])
            
            column_tuple = tuple(column)

            if column_tuple in count_rows:
                pairs += count_rows[column_tuple]

        return pairs