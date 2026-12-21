class Solution:
    def decodeString(self, s: str) -> str:
        if not s:
            return ""
        
        if "[" not in s:
            return s

        stack = []
        for i in s:
            if i != "]":
                stack.append(i)
            else:
                letter = ""
                while stack and stack[-1] != "[":
                    letter = stack.pop() + letter
                    
                if stack:
                    stack.pop()             

                multiplier = ""
                while stack and stack[-1].isdigit():
                    multiplier = stack.pop() + multiplier
                
                repetition = int(multiplier) if multiplier else 1
                stack.append(letter * repetition)

        return "".join(stack)