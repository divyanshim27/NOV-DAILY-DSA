# Find and Replace Pattern (LeetCode 890)
class Solution:
    def findAndReplacePattern(self, words: list[str], pattern: str) -> list[str]:
        def matches(word: str) -> bool:
            if len(word) != len(pattern):
                return False
            w_to_p = {}
            p_to_w = {}
            for i in range(len(word)):
                w, p = word[i], pattern[i]
                if w in w_to_p and w_to_p[w] != p:
                    return False
                if p in p_to_w and p_to_w[p] != w:
                    return False
                w_to_p[w] = p
                p_to_w[p] = w
            return True

        res = []
        for w in words:
            if matches(w):
                res.append(w)
        return res
