# Longest Repeating Character Replacement (LeetCode 424)
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        l = 0
        max_freq = 0
        max_len = 0
        for r in range(len(s)):
            ch = s[r]
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1
            if freq[ch] > max_freq:
                max_freq = freq[ch]
            while (r - l + 1) - max_freq > k:
                freq[s[l]] -= 1
                l += 1
            if r - l + 1 > max_len:
                max_len = r - l + 1
        return max_len
