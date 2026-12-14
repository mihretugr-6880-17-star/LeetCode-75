class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = 'aeiou' 'AEIOU'

        vowels_in_sentence = []
        for letters in s:
            if letters in vowels:
                vowels_in_sentence.append(letters)

        output = []        
        for letters in s:
            if letters in vowels:
                output.append(vowels_in_sentence.pop())
            else:
                output.append(letters)

        return "".join(output)