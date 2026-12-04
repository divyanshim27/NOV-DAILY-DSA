# Zigzag Conversion (LeetCode 6)
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s
        rows = [[] for _ in range(numRows)]
        curr_row = 0
        step = 1
        for ch in s:
            rows[curr_row].append(ch)
            if curr_row == 0:
                step = 1
            elif curr_row == numRows - 1:
                step = -1
            curr_row += step

        out = ""
        for row in rows:
            for ch in row:
                out += ch
        return out
