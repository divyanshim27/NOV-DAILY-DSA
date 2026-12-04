# Mixed String Pattern Review - Q3: Group Shifted Strings (LeetCode 249)
class Solution:
    def groupStrings(self, strings: list[str]) -> list[list[str]]:
        groups = {}
        for s in strings:
            key = []
            base = ord(s[0])
            for ch in s:
                diff = (ord(ch) - base) % 26
                key.append(diff)
            key_tuple = tuple(key)
            if key_tuple not in groups:
                groups[key_tuple] = []
            groups[key_tuple].append(s)

        res = []
        for k in groups:
            res.append(groups[k])
        return res
