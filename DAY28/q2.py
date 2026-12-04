# Check If a Word Occurs As Prefix of Any Word in a Sentence (LeetCode 1455)
class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        words = []
        start = 0
        n = len(sentence)
        for i in range(n + 1):
            if i == n or sentence[i] == " ":
                if i > start:
                    words.append(sentence[start:i])
                start = i + 1

        m = len(searchWord)
        for idx in range(len(words)):
            w = words[idx]
            if len(w) >= m:
                matched = True
                for k in range(m):
                    if w[k] != searchWord[k]:
                        matched = False
                        break
                if matched:
                    return idx + 1

        return -1
