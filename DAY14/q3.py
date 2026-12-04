# Sort Characters By Frequency (LeetCode 451)
class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        for ch in s:
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1

        buckets = [[] for _ in range(len(s) + 1)]
        for ch in freq:
            count = freq[ch]
            buckets[count].append(ch)

        res = []
        for count in range(len(s), 0, -1):
            for ch in buckets[count]:
                for _ in range(count):
                    res.append(ch)

        out = ""
        for ch in res:
            out += ch
        return out
