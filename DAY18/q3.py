# Repeated DNA Sequences (LeetCode 187)
class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        seen = {}
        added = {}
        res = []
        n = len(s)
        for i in range(n - 9):
            sub = s[i : i + 10]
            if sub in seen:
                if sub not in added:
                    res.append(sub)
                    added[sub] = 1
            else:
                seen[sub] = 1
        return res
