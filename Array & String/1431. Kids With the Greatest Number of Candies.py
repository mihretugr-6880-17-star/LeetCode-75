class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        if not candies:
            return []
        num_of_candies = max(candies)
        result = []
 
        for i in candies:
            if i + extraCandies >= num_of_candies:
                result.append(True)
            else:
                result.append(False)
        
        return result 
