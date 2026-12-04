# Shortest Palindrome (LeetCode 214)
class Solution:
    def shortestPalindrome(self, s: str) -> str:
        n = len(s)
        if n <= 1:
            return s

        def is_pal_prefix(end_idx: int) -> bool:
            l, r = 0, end_idx
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        longest_prefix_end = 0
        for end_idx in range(n - 1, -1, -1):
            if is_pal_prefix(end_idx):
                longest_prefix_end = end_idx
                break

        suffix = s[longest_prefix_end + 1 :]
        rev_suffix = ""
        for i in range(len(suffix) - 1, -1, -1):
            rev_suffix += suffix[i]

        return rev_suffix + s
