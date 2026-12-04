# Convert a Number to Hexadecimal (LeetCode 405)
class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"

        if num < 0:
            num = (1 << 32) + num

        hex_chars = "0123456789abcdef"
        digits = []
        while num > 0:
            rem = num & 15
            digits.append(hex_chars[rem])
            num >>= 4

        out = ""
        for i in range(len(digits) - 1, -1, -1):
            out += digits[i]
        return out
