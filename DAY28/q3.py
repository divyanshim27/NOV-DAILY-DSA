# Smallest String With A Given Numeric Value / K Vowels Prefix Window
class Solution:
    def smallestStringWithKVowels(self, s: str, k: int) -> str:
        # Returns lexicographically smallest substring of length k if available, else ""
        if k <= 0 or k > len(s):
            return ""

        best = None
        for i in range(len(s) - k + 1):
            sub = s[i : i + k]
            if best is None or sub < best:
                best = sub
        return best if best is not None else ""
