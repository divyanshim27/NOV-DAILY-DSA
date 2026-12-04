# Longest Common Prefix (LeetCode 14)
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        first = strs[0]
        for i in range(len(first)):
            ch = first[i]
            for j in range(1, len(strs)):
                w = strs[j]
                if i >= len(w) or w[i] != ch:
                    return first[:i]
        return first
