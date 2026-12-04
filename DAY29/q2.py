# Mixed String Pattern Review - Q2: First Unique Character in a String (LeetCode 387)
class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq[ch] + 1 if ch in freq else 1
        for i in range(len(s)):
            if freq[s[i]] == 1:
                return i
        return -1
