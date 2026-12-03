class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == '(' or c == '{' or c == '[':
                stack.append(c)
            elif c == ')':
                if not stack:
                    return False
                opener = stack.pop()
                if opener != '(':
                    return False
            elif c == '}':
                if not stack:
                    return False
                opener = stack.pop()
                if opener != '{':
                    return False
            elif c == ']':
                if not stack:
                    return False
                opener = stack.pop()
                if opener != '[':
                    return False
            else:
                # should never happen
                return False
        return not stack # true if stack cleared


"""
implementation note: you want to keep an eye out for is when 
there's a closer bracket without anything in the stack; you wouldn't want to attempt to pop
from an empty list
"""
        