# Maximum Number of Vowels in a Substring of Given Length (LeetCode 1456)
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {'a': 1, 'e': 1, 'i': 1, 'o': 1, 'u': 1}
        curr = 0
        for i in range(k):
            if s[i] in vowels:
                curr += 1
        best = curr
        for i in range(k, len(s)):
            if s[i] in vowels:
                curr += 1
            if s[i - k] in vowels:
                curr -= 1
            if curr > best:
                best = curr
        return best
