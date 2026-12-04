# Minimum Changes to Make Alternating Binary String (LeetCode 1758)
class Solution:
    def minOperations(self, s: str) -> int:
        # Pattern A starts with '0' at even index; Pattern B starts with '1' at even index
        diff_a = 0
        diff_b = 0
        for i in range(len(s)):
            exp_a = '0' if (i % 2 == 0) else '1'
            exp_b = '1' if (i % 2 == 0) else '0'
            if s[i] != exp_a:
                diff_a += 1
            if s[i] != exp_b:
                diff_b += 1
        return diff_a if diff_a < diff_b else diff_b
