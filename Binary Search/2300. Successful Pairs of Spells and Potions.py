class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        if not spells:
            return []
        
        if not potions:
            return [0] * len(spells)

        potions.sort()
        total_potions = len(potions)
        pairs = []

        for i in spells:
            if i * potions[-1] < success:
                pairs.append(0)
                continue

            if i * potions[0] >= success:
                pairs.append(total_potions)
                continue

            low = 0
            high = total_potions - 1
            first_successful = total_potions

            while low <= high:
                mid = (low + high) // 2

                if i * potions[mid] >= success:
                    first_successful = mid
                    high = mid - 1
                else:
                    low = mid + 1

            pairs.append(total_potions - first_successful)

        return pairs