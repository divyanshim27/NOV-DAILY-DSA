# Text Justification (LeetCode 68)
class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        res = []
        i = 0
        n = len(words)
        while i < n:
            j = i
            line_len = 0
            while j < n and line_len + len(words[j]) + (j - i) <= maxWidth:
                line_len += len(words[j])
                j += 1

            num_words = j - i
            spaces_needed = maxWidth - line_len
            line = ""

            if j == n or num_words == 1:
                for k in range(i, j):
                    line += words[k]
                    if k < j - 1:
                        line += " "
                while len(line) < maxWidth:
                    line += " "
            else:
                gaps = num_words - 1
                base_spaces = spaces_needed // gaps
                extra = spaces_needed % gaps
                for k in range(i, j):
                    line += words[k]
                    if k < j - 1:
                        sp = base_spaces + (1 if (k - i) < extra else 0)
                        for _ in range(sp):
                            line += " "

            res.append(line)
            i = j
        return res
