# Decode String (LeetCode 394)
class Solution:
    def decodeString(self, s: str) -> str:
        num_stack = []
        str_stack = []
        curr_str = []
        curr_num = 0
        for ch in s:
            code = ord(ch)
            if 48 <= code <= 57:
                curr_num = curr_num * 10 + (code - 48)
            elif ch == '[':
                num_stack.append(curr_num)
                prev = ""
                for c in curr_str:
                    prev += c
                str_stack.append(prev)
                curr_num = 0
                curr_str = []
            elif ch == ']':
                repeat = num_stack.pop()
                prev_str = str_stack.pop()
                seg = ""
                for c in curr_str:
                    seg += c
                repeated = ""
                for _ in range(repeat):
                    repeated += seg
                curr_str = [prev_str + repeated]
            else:
                curr_str.append(ch)
        out = ""
        for c in curr_str:
            out += c
        return out
