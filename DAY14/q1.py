# Find Resultant Array After Removing Anagrams (LeetCode 2273)
class Solution:
    def removeAnagrams(self, words: list[str]) -> list[str]:
        def sig(w: str) -> tuple:
            cnt = [0] * 26
            for ch in w:
                cnt[ord(ch) - 97] += 1
            return tuple(cnt)

        res = [words[0]]
        prev_sig = sig(words[0])
        for i in range(1, len(words)):
            curr_sig = sig(words[i])
            if curr_sig != prev_sig:
                res.append(words[i])
                prev_sig = curr_sig
        return res
