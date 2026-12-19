class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        l0 = len(s)
        l = []

        for word in words:
            if l0==0:
                break
            if len(word)<=l0:
                l.append(word)
                l0 -= len(word)
            else:
                return False
        
        return "".join(l) == s
