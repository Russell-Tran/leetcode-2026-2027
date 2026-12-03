class Item:
    def __init__(self, val, lastMin):
        self.val = val
        self.lastMin = lastMin

class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, value: int) -> None:
        lastMin = value
        if self.stack:
            lastMin = min(lastMin, self.stack[-1].lastMin)
        self.stack.append(Item(value, lastMin))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1].val

    def getMin(self) -> int:
        return self.stack[-1].lastMin


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()