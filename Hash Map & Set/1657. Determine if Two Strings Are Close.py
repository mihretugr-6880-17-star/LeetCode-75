class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False

        if word1 == word2:
            return True

        if set(word1) != set(word2):
            return False

        counts1 = {}
        for char in word1:
            if char in counts1:
                counts1[char] += 1
            else:
                counts1[char] = 1

        counts2 = {}
        for char in word2:
            if char in counts2:
                counts2[char] += 1
            else:
                counts2[char] = 1

        return sorted(counts1.values()) == sorted(counts2.values())