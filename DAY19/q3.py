# Maximum Score After Splitting a String (LeetCode 1422)
class Solution:
    def maxScore(self, s: str) -> int:
        ones = 0
        for ch in s:
            if ch == '1':
                ones += 1
        zeros = 0
        best = 0
        for i in range(len(s) - 1):
            if s[i] == '0':
                zeros += 1
            else:
                ones -= 1
            if zeros + ones > best:
                best = zeros + ones
        return best
