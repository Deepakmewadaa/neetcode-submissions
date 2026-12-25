class MinStack:

    def __init__(self):
        self.stack = []
        self.mini = float('inf')

    def push(self, val: int) -> None:
        if val < self.mini:
            newval = 2*val - self.mini
            self.stack.append(newval)
            self.mini = val
        else:
            self.stack.append(val)

    def pop(self) -> None:
        if self.stack[-1]<self.mini:
            val = self.stack.pop()
            self.mini = 2*self.mini - val
        else:
            self.stack.pop()

    def top(self) -> int:
        if self.mini > self.stack[-1]:
            return self.mini
        else:
            return self.stack[-1]

    def getMin(self) -> int:
        return self.mini
