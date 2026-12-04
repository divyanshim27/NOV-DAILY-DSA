# Longest Nice Substring (LeetCode 1763)
class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        n = len(s)
        if n < 2:
            return ""

        present = {}
        for ch in s:
            present[ch] = 1

        for i in range(n):
            code = ord(s[i])
            if 65 <= code <= 90:
                partner = chr(code + 32)
            elif 97 <= code <= 122:
                partner = chr(code - 32)
            else:
                partner = s[i]

            if partner not in present:
                left = self.longestNiceSubstring(s[:i])
                right = self.longestNiceSubstring(s[i + 1 :])
                return left if len(left) >= len(right) else right

        return s
