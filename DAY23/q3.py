# Check If One String Swap Can Make Strings Equal (LeetCode 1790)
class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        if len(s1) != len(s2):
            return False

        diff_idx = []
        for i in range(len(s1)):
            if s1[i] != s2[i]:
                diff_idx.append(i)
                if len(diff_idx) > 2:
                    return False

        if len(diff_idx) == 0:
            return True
        if len(diff_idx) != 2:
            return False

        i, j = diff_idx[0], diff_idx[1]
        return s1[i] == s2[j] and s1[j] == s2[i]
