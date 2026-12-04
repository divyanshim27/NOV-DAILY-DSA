# Number of Good Ways to Split a String (LeetCode 1525)
class Solution:
    def numSplits(self, s: str) -> int:
        right = {}
        for ch in s:
            right[ch] = right[ch] + 1 if ch in right else 1
        left = {}
        good = 0
        for ch in s:
            left[ch] = left[ch] + 1 if ch in left else 1
            right[ch] -= 1
            if right[ch] == 0:
                del right[ch]
            if len(left) == len(right):
                good += 1
        return good
