# Count Vowel Strings in Ranges (LeetCode 2559)
class Solution:
    def vowelStrings(self, words: list[str], queries: list[list[int]]) -> list[int]:
        vowels = {'a': 1, 'e': 1, 'i': 1, 'o': 1, 'u': 1}
        n = len(words)
        pref = [0] * (n + 1)
        for i in range(n):
            w = words[i]
            val = 1 if (w[0] in vowels and w[len(w) - 1] in vowels) else 0
            pref[i + 1] = pref[i] + val
        res = []
        for q in queries:
            l, r = q[0], q[1]
            res.append(pref[r + 1] - pref[l])
        return res
