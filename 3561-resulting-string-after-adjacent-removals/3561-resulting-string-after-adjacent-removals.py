class Solution:
    def check(self,c1:str,c2:str) -> bool:
        v = abs(ord(c1)-ord(c2))
        return v==1 or v==25

    def resultingString(self, s: str) -> str:
        stack = []
        for char in s:
            if stack and self.check(stack[-1],char): 
                stack.pop()
                continue
            stack.append(char)

        if stack:
            return "".join(stack)
        return ""