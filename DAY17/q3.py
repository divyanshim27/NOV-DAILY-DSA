# Sum of Prefix Scores of Strings (LeetCode 2416)
class Solution:
    def sumPrefixScores(self, words: list[str]) -> list[int]:
        trie = {}
        for w in words:
            node = trie
            for ch in w:
                if ch not in node:
                    node[ch] = {'#': 0}
                node = node[ch]
                node['#'] += 1
        res = []
        for w in words:
            node = trie
            score = 0
            for ch in w:
                node = node[ch]
                score += node['#']
            res.append(score)
        return res
