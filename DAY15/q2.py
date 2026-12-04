# Repeated Substring Pattern (LeetCode 459)
class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        for length in range(1, (n // 2) + 1):
            if n % length == 0:
                ok = True
                for i in range(length, n):
                    if s[i] != s[i % length]:
                        ok = False
                        break
                if ok:
                    return True
        return False
