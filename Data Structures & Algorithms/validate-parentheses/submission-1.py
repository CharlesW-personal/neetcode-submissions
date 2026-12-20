class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        mapping = {"]":"[", "}":"{", ")":"("}

        for i in s:
            if i in mapping.values():
                stack.append(i)
                print(stack)
            elif i in mapping.keys():
                print(i)
                if len(stack) > 0 and stack[-1] == mapping[i]:
                    stack.pop()
                else:
                    return False
        
        
        return len(stack) == 0
