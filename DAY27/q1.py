# Sort Characters By Frequency (LeetCode 451)
class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        for ch in s:
            freq[ch] = freq[ch] + 1 if ch in freq else 1

        buckets = [[] for _ in range(len(s) + 1)]
        for ch in freq:
            cnt = freq[ch]
            buckets[cnt].append(ch)

        out = ""
        for cnt in range(len(s), 0, -1):
            for ch in buckets[cnt]:
                for _ in range(cnt):
                    out += ch
        return out
