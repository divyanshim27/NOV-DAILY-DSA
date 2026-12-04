# Max Consecutive Characters (LeetCode 1446)
class Solution:
    def maxPower(self, s: str) -> int:
        n = len(s)
        if n == 0:
            return 0

        best = 1
        curr = 1
        for i in range(1, n):
            if s[i] == s[i - 1]:
                curr += 1
                if curr > best:
                    best = curr
            else:
                curr = 1
        return best
