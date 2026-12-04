# Minimum Window Substring (LeetCode 76)
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""
        need = {}
        for ch in t:
            need[ch] = need[ch] + 1 if ch in need else 1
        window = {}
        have = 0
        required = len(need)
        best_len = len(s) + 1
        best_start = 0
        l = 0
        for r in range(len(s)):
            ch = s[r]
            window[ch] = window[ch] + 1 if ch in window else 1
            if ch in need and window[ch] == need[ch]:
                have += 1
            while have == required:
                if r - l + 1 < best_len:
                    best_len = r - l + 1
                    best_start = l
                left_ch = s[l]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    have -= 1
                l += 1
        return "" if best_len > len(s) else s[best_start : best_start + best_len]
