# Rearrange Characters to Make Target String (LeetCode 2287)
class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        s_freq = {}
        for ch in s:
            s_freq[ch] = s_freq[ch] + 1 if ch in s_freq else 1

        t_freq = {}
        for ch in target:
            t_freq[ch] = t_freq[ch] + 1 if ch in t_freq else 1

        ans = None
        for ch in t_freq:
            have = s_freq[ch] if ch in s_freq else 0
            need = t_freq[ch]
            copies = have // need
            if ans is None or copies < ans:
                ans = copies

        return ans if ans is not None else 0
