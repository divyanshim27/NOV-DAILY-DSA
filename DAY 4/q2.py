class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        common = {}
        for ch in words[0]:
            common[ch] = common.get(ch, 0) + 1
            
        for i in range(1, len(words)):
            curr = {}
            for ch in words[i]:
                curr[ch] = curr.get(ch, 0) + 1
                
            for ch in list(common.keys()):
                if ch in curr:
                    if curr[ch] < common[ch]:
                        common[ch] = curr[ch]
                else:
                    del common[ch]
                    
        res = []
        for ch, count in common.items():
            for _ in range(count):
                res.append(ch)
        return res