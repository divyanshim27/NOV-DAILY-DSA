# Add Strings (LeetCode 415)
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i, j = len(num1) - 1, len(num2) - 1
        carry = 0
        res = []
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += ord(num1[i]) - 48
                i -= 1
            if j >= 0:
                total += ord(num2[j]) - 48
                j -= 1
            res.append(chr((total % 10) + 48))
            carry = total // 10

        l, r = 0, len(res) - 1
        while l < r:
            res[l], res[r] = res[r], res[l]
            l += 1
            r -= 1
        return "".join(res)
