class MinStack:

    def __init__(self):
        # Keep 2 stacks, 1 for the current lowest value,
        # and 1 for the actual current stack
        self.min_stack = []
        self.cur_stack = []

    def push(self, val: int) -> None:
        # Push lowest current value to min_stack
        if self.min_stack:
            self.min_stack.append(min(val, self.min_stack[-1]))
        # Push value if min_stack empty
        else:
            self.min_stack.append(val)

        # Add val to the actual stack
        self.cur_stack.append(val)

    def pop(self) -> None:
        self.min_stack.pop()
        self.cur_stack.pop()

    def top(self) -> int:
        return self.cur_stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
