class Solution:
    def replaceDigits(self, s: str) -> str:
        alph = 'abcdefghijklmnopqrstuvwxyz'
        d = {ord(char):char for char in alph}
        ans = []

        for i in range(len(s)):
            if i%2:
                ans.append(d[ord(ans[-1])+int(s[i])])
            else:
                ans.append(s[i])

        return ''.join(ans)