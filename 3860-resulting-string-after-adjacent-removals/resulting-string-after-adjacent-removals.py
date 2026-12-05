class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        for i in s:
            if stack:
                diff=abs(ord(i)-ord(stack[-1]))
                if diff==1 or diff==25:
                    stack.pop()
                else:
                    stack.append(i)
            else:
                stack.append(i)
        return "".join(stack)
        