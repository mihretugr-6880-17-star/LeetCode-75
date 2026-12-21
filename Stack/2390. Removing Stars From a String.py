class Solution:
    def removeStars(self, s: str) -> str:
        if not s:
            return ""
        
        if "*" not in s:
            return s

        stack = []

        for i in s:
            if i == "*":
                if stack:
                    stack.pop()
            else:
                stack.append(i)

        return "".join(stack)