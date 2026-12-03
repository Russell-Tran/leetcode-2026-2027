class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for token in tokens:
            if token not in '+-/*':
                stack.append(int(token))
            else:
                b, a = stack.pop(), stack.pop() # important!! The order is reversed because of the recency
                if token == '+':
                    c = a + b
                elif token == '-':
                    c = a - b
                elif token == '/':
                    c = int(a / b)
                else:
                    # token == '*'
                    c = a * b
                stack.append(c)
        return stack[0]


"""
notes to self:
- arithmetic order of operations (multiplication and division before addition and subtraction) doesnt seem applied here in the way one might assume - it's just from the stream of tokens we see that the operators apply
most closely to the most recent 2 integers

- when popping from the stack, ensure that a and b have their order reversed to reflect the recency

"""