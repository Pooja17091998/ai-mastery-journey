class MinStack:

    def __init__(self):
        # Initialize our two standard lists to act as stacks
        self.main_stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.main_stack.append(val)
        
        # If min_stack is empty, this val is the current minimum.
        # Otherwise, compare it with the current minimum at the top of min_stack.
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            current_min = min(val, self.min_stack[-1])
            self.min_stack.append(current_min)

    def pop(self) -> None:
        if self.main_stack:
            self.main_stack.pop()
            self.min_stack.pop()

    def top(self) -> int:
        # Return the last item in the main stack array
        return self.main_stack[-1] if self.main_stack else None

    def getMin(self) -> int:
        # Return the last item in the min stack array
        return self.min_stack[-1] if self.min_stack else None


# --- Testing the MinStack ---
obj = MinStack()
obj.push(-2)
obj.push(0)
obj.push(-3)

print("--- After pushing -2, 0, -3 ---")
print(f"Current Minimum: {obj.getMin()}") # Expected: -3
print(f"Top Element: {obj.top()}")        # Expected: -3

obj.pop() # Removes -3

print("\n--- After popping the top element ---")
print(f"Current Top Element: {obj.top()}")    # Expected: 0
print(f"New Current Minimum: {obj.getMin()}") # Expected: -2