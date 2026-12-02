class Solution:
    def capitalizeTitle(self, title: str) -> str:
        chars = list(title)
        n = len(chars)
        i = 0
        
        while i < n:
            start = i
            while i < n and chars[i] != ' ':
                code = ord(chars[i])
                if 65 <= code <= 90:
                    chars[i] = chr(code + 32)
                i += 1
                
            if i - start > 2:
                chars[start] = chr(ord(chars[start]) - 32)
                
            i += 1
            
        return "".join(chars)