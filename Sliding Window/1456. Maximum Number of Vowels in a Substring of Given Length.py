class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        if not s or k <= 0 or k > len(s):
            return 0
    
        vowels = "aeiou"
        current_vowels = 0

        for i in range(k):
            if s[i] in vowels: 
                current_vowels += 1
        
        max_vowels = current_vowels

        for i in range(k, len(s)):
            if s[i] in vowels:
                current_vowels += 1

            if s[i - k] in vowels:
                current_vowels -= 1

            if current_vowels > max_vowels:
                max_vowels = current_vowels

        return max_vowels