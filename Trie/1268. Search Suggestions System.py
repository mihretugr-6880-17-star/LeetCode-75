class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        if not searchWord:
            return []

        if not products:
            return [[] for _ in searchWord]

        matches = sorted(products)
        suggestions = []

        for i in range(len(searchWord)):
            letter = searchWord[i]
            next_matches = []

            for product in matches:
                if i < len(product) and product[i] == letter:
                    next_matches.append(product)

            matches = next_matches
            suggestions.append(matches[:3])

        return suggestions