class MinStack:

    def __init__(self):
        self.stack = []
        self.mini = float('inf')


    def push(self, val: int) -> None:
        self.stack.append(val)
        self.mini = min(self.mini, val)

    def pop(self) -> None:
        ele = self.stack.pop()
        if ele == self.mini:
            self.mini = float('inf')
            for i in range(len(self.stack)):
                self.mini = min(self.mini, self.stack[i])

    def top(self) -> int:
        return self.stack[len(self.stack)-1]

    def getMin(self) -> int:
        return self.mini
