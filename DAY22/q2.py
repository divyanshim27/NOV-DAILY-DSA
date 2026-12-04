# Count and Say (LeetCode 38)
class Solution:
    def countAndSay(self, n: int) -> str:
        curr = "1"
        for _ in range(1, n):
            nxt = ""
            i = 0
            m = len(curr)
            while i < m:
                ch = curr[i]
                cnt = 0
                while i < m and curr[i] == ch:
                    i += 1
                    cnt += 1
                nxt += str(cnt) + ch
            curr = nxt
        return curr
