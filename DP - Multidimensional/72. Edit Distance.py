class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if word1 == word2:
            return 0

        if not word1:
            return len(word2)

        if not word2:
            return len(word1)

        if len(word1) == 1:
            if word1 in word2:
                return len(word2) - 1 
            else:
                return len(word2)

        if len(word2) == 1:
            if word2 in word1:
                return len(word1) - 1 
            else:
                return len(word1)
                        

        rows = len(word1)
        columns = len(word2)

        grid = [[0] * (columns + 1) for i in range(rows + 1)]

        for r in range(rows + 1):
            grid[r][0] = r

        for c in range(columns + 1):
            grid[0][c] = c

        for r in range(1, rows + 1):
            for c in range(1, columns + 1):
                if word1[r - 1] == word2[c - 1]:
                    grid[r][c] = grid[r - 1][c - 1]
                else:
                    delete_cost = grid[r - 1][c]
                    insert_cost = grid[r][c - 1]
                    replace_cost = grid[r - 1][c - 1]
                    grid[r][c] = 1 + min(delete_cost, insert_cost, replace_cost)

        return grid[rows][columns]