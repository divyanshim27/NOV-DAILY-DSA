class Solution:
    def isPalindrome(self, s: str) -> bool:
        def is_alnum(ch: str) -> bool:
            c = ord(ch)
            return (48 <= c <= 57) or (65 <= c <= 90) or (97 <= c <= 122)

        def to_lower(ch: str) -> str:
            c = ord(ch)
            if 65 <= c <= 90:
                return chr(c + 32)
            return ch

        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not is_alnum(s[l]):
                l += 1
            while l < r and not is_alnum(s[r]):
                r -= 1

            if to_lower(s[l]) != to_lower(s[r]):
                return False
            l += 1
            r -= 1

        return True