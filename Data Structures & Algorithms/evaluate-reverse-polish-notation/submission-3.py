class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        for i in range(len(tokens)):
            a = tokens[i]

            if a == "+":           
                b, c = stack.pop(), stack.pop()
                stack.append(b+c)
            elif a == "-":
                b, c = stack.pop(), stack.pop()
                stack.append(c-b)
            elif a == "*":
                b, c = stack.pop(), stack.pop()
                stack.append(b*c)
            elif a == "/":
                b, c = stack.pop(), stack.pop()
                stack.append(int(c/b))
            else:
                stack.append(int(a))

        return stack[0]