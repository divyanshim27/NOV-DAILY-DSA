# Longest Nice Substring (LeetCode 1763)
class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        if len(s) < 2:
            return ""
        chars = {}
        for ch in s:
            chars[ch] = 1
        for i in range(len(s)):
            code = ord(s[i])
            partner = chr(code + 32) if 65 <= code <= 90 else chr(code - 32)
            if partner not in chars:
                left = self.longestNiceSubstring(s[:i])
                right = self.longestNiceSubstring(s[i + 1:])
                return left if len(left) >= len(right) else right
        return s
