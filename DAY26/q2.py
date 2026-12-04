# Count Substrings with Only One Distinct Letter (LeetCode 1180)
class Solution:
    def countLetters(self, s: str) -> int:
        n = len(s)
        if n == 0:
            return 0

        total = 0
        run_len = 1
        for i in range(1, n):
            if s[i] == s[i - 1]:
                run_len += 1
            else:
                total += (run_len * (run_len + 1)) // 2
                run_len = 1

        total += (run_len * (run_len + 1)) // 2
        return total
