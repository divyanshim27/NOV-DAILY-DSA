# Reverse Words in a String (LeetCode 151)
class Solution:
    def reverseWords(self, s: str) -> str:
        words = []
        n = len(s)
        i = 0
        while i < n:
            while i < n and s[i] == ' ':
                i += 1
            if i >= n:
                break
            start = i
            while i < n and s[i] != ' ':
                i += 1
            words.append(s[start:i])

        l, r = 0, len(words) - 1
        while l < r:
            words[l], words[r] = words[r], words[l]
            l += 1
            r -= 1

        return " ".join(words)
