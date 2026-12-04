# Reorganize String (LeetCode 767)
class Solution:
    def reorganizeString(self, s: str) -> str:
        n = len(s)
        freq = {}
        max_cnt = 0
        for ch in s:
            freq[ch] = freq[ch] + 1 if ch in freq else 1
            if freq[ch] > max_cnt:
                max_cnt = freq[ch]

        if max_cnt > (n + 1) // 2:
            return ""

        # Order distinct characters by descending frequency (selection scan)
        chars = []
        counts = []
        for ch in freq:
            chars.append(ch)
            counts.append(freq[ch])

        m = len(chars)
        for i in range(m):
            best_j = i
            for j in range(i + 1, m):
                if counts[j] > counts[best_j]:
                    best_j = j
            chars[i], chars[best_j] = chars[best_j], chars[i]
            counts[i], counts[best_j] = counts[best_j], counts[i]

        res = [""] * n
        idx = 0
        for k in range(m):
            ch = chars[k]
            cnt = counts[k]
            for _ in range(cnt):
                if idx >= n:
                    idx = 1
                res[idx] = ch
                idx += 2

        out = ""
        for ch in res:
            out += ch
        return out
