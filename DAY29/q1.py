# Mixed String Pattern Review - Q1: Valid Anagram (LeetCode 242)
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freq = [0] * 26
        for i in range(len(s)):
            freq[ord(s[i]) - 97] += 1
            freq[ord(t[i]) - 97] -= 1
        for count in freq:
            if count != 0:
                return False
        return True
