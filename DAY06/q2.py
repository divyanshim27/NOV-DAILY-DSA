# Longest Palindromic Substring (LeetCode 5)
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        best_start = 0
        best_len = 1

        for i in range(n):
            for l, r in ((i, i), (i, i + 1)):
                while l >= 0 and r < n and s[l] == s[r]:
                    curr_len = r - l + 1
                    if curr_len > best_len:
                        best_len = curr_len
                        best_start = l
                    l -= 1
                    r += 1

        return s[best_start : best_start + best_len]
