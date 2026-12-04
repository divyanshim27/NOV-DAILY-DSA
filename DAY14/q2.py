# Minimum Number of Steps to Make Two Strings Anagram (LeetCode 1347)
class Solution:
    def minSteps(self, s: str, t: str) -> int:
        freq = [0] * 26
        for i in range(len(s)):
            freq[ord(s[i]) - 97] += 1
            freq[ord(t[i]) - 97] -= 1
        steps = 0
        for count in freq:
            if count > 0:
                steps += count
        return steps
