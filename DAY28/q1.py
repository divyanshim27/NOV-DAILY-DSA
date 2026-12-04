# Longest Word With All Prefixes Present (LeetCode 1858)
class Solution:
    def longestWord(self, words: list[str]) -> str:
        # Manual lexicographical sort of words
        n = len(words)
        arr = []
        for w in words:
            arr.append(w)

        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]

        valid = {"": 1}
        best = ""
        for w in arr:
            prefix = w[: len(w) - 1]
            if prefix in valid:
                valid[w] = 1
                if len(w) > len(best):
                    best = w

        return best
