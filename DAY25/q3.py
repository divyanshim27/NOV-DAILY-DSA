# Add Strings (LeetCode 415)
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i, j = len(num1) - 1, len(num2) - 1
        carry = 0
        digits = []

        while i >= 0 or j >= 0 or carry > 0:
            total = carry
            if i >= 0:
                total += ord(num1[i]) - 48
                i -= 1
            if j >= 0:
                total += ord(num2[j]) - 48
                j -= 1
            digits.append(chr((total % 10) + 48))
            carry = total // 10

        out = ""
        for k in range(len(digits) - 1, -1, -1):
            out += digits[k]
        return out
