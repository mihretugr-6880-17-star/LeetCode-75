class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if not text1 or not text2:
            return 0

        if text1 == text2:
            return len(text1)

        if len(text1) == 1:
            return 1 if text1 in text2 else 0

        if len(text2) == 1:
            return 1 if text2 in text1 else 0

        if not (set(text1) & set(text2)):
            return 0

        rows = len(text1)
        columns = len(text2)

        grid = [[0] * (columns + 1) for _ in range(rows + 1)]

        for r in range(1, rows + 1):
            for i in range(1, columns + 1):
                skip_text1 = grid[r - 1][i]
                skip_text2 = grid[r][i - 1]
                match = grid[r - 1][i - 1] + (1 if text1[r - 1] == text2[i - 1] else 0)
                grid[r][i] = max(skip_text1, skip_text2, match)

        return grid[rows][columns]