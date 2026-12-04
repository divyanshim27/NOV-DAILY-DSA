# Determine if Two Strings Are Close (LeetCode 1657)
class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False

        f1 = [0] * 26
        f2 = [0] * 26
        for i in range(len(word1)):
            f1[ord(word1[i]) - 97] += 1
            f2[ord(word2[i]) - 97] += 1

        for idx in range(26):
            if (f1[idx] == 0) != (f2[idx] == 0):
                return False

        c1 = {}
        c2 = {}
        for idx in range(26):
            if f1[idx] > 0:
                v1 = f1[idx]
                c1[v1] = c1[v1] + 1 if v1 in c1 else 1
            if f2[idx] > 0:
                v2 = f2[idx]
                c2[v2] = c2[v2] + 1 if v2 in c2 else 1

        return c1 == c2
