# Count Vowel Substrings of a String (LeetCode 2062)
class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        vowels = {'a': 1, 'e': 1, 'i': 1, 'o': 1, 'u': 1}
        n = len(word)
        count = 0
        for i in range(n):
            if word[i] not in vowels:
                continue
            seen = {}
            for j in range(i, n):
                if word[j] not in vowels:
                    break
                seen[word[j]] = 1
                if len(seen) == 5:
                    count += 1
        return count
