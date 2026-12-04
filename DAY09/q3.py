# String to Integer - atoi (LeetCode 8)
class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        i = 0
        while i < n and s[i] == ' ':
            i += 1
        if i == n:
            return 0

        sign = 1
        if s[i] == '-':
            sign = -1
            i += 1
        elif s[i] == '+':
            i += 1

        num = 0
        INT_MAX = 2147483647
        INT_MIN = -2147483648

        while i < n and 48 <= ord(s[i]) <= 57:
            digit = ord(s[i]) - 48
            num = num * 10 + digit
            if sign * num >= INT_MAX:
                return INT_MAX
            if sign * num <= INT_MIN:
                return INT_MIN
            i += 1

        return sign * num
