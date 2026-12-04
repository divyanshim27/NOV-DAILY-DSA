# Find All Anagrams in a String (LeetCode 438)
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        n, m = len(s), len(p)
        if m > n:
            return []
        p_count = {}
        window = {}
        for i in range(m):
            p_count[p[i]] = p_count[p[i]] + 1 if p[i] in p_count else 1
            window[s[i]] = window[s[i]] + 1 if s[i] in window else 1
        res = []
        if window == p_count:
            res.append(0)
        l = 0
        for r in range(m, n):
            ch_r = s[r]
            window[ch_r] = window[ch_r] + 1 if ch_r in window else 1
            ch_l = s[l]
            window[ch_l] -= 1
            if window[ch_l] == 0:
                del window[ch_l]
            l += 1
            if window == p_count:
                res.append(l)
        return res
