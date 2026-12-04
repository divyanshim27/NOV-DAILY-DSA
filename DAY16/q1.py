# Longest Substring Without Repeating Characters (LeetCode 3)
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq = {}
        l = 0
        max_len = 0
        for r in range(len(s)):
            ch = s[r]
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1
            while freq[ch] > 1:
                freq[s[l]] -= 1
                l += 1
            if r - l + 1 > max_len:
                max_len = r - l + 1
        return max_len
