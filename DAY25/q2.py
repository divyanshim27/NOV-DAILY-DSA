# Add Binary (LeetCode 67)
class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i, j = len(a) - 1, len(b) - 1
        carry = 0
        digits = []

        while i >= 0 or j >= 0 or carry > 0:
            total = carry
            if i >= 0:
                total += ord(a[i]) - 48
                i -= 1
            if j >= 0:
                total += ord(b[j]) - 48
                j -= 1
            digits.append(chr((total % 2) + 48))
            carry = total // 2

        out = ""
        for k in range(len(digits) - 1, -1, -1):
            out += digits[k]
        return out
