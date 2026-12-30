class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for p in s:
            if p == "[" or p == "{" or p == "(":
                stack.append(p)
            else:
                if len(stack) == 0:
                    return False
                last = stack.pop()
                if p == "]" and last != "[":
                    return False
                if p == "}" and last != "{":
                    return False
                if p == ")" and last != "(":
                    return False
            
        return len(stack) == 0