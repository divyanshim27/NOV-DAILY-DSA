# Backspace String Compare (LeetCode 844)
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(st: str) -> list[str]:
            res = []
            for ch in st:
                if ch == '#':
                    if res:
                        res.pop()
                else:
                    res.append(ch)
            return res

        return build(s) == build(t)
