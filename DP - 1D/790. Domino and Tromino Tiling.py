class Solution:
    def numTilings(self, n: int) -> int:            
        if n <= 0:
            return 0

        if n == 1:
            return 1

        if n == 2:
            return 2

        if n == 3:
            return 5

        three_columns_back = 1  
        two_columns_back = 2    
        one_column_back = 5   

        for i in range(4, n + 1):
            next_ways = (2 * one_column_back + three_columns_back) % (10**9 + 7)
            three_columns_back = two_columns_back
            two_columns_back = one_column_back
            one_column_back = next_ways

        return one_column_back
