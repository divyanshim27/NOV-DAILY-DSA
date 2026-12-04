# Add Binary (LeetCode 67)
class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i, j = len(a) - 1, len(b) - 1
        carry = 0
        res = []
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += ord(a[i]) - 48
                i -= 1
            if j >= 0:
                total += ord(b[j]) - 48
                j -= 1
            res.append(chr((total % 2) + 48))
            carry = total // 2

        l, r = 0, len(res) - 1
        while l < r:
            res[l], res[r] = res[r], res[l]
            l += 1
            r -= 1
        return "".join(res)
