MATCHING = {')': '(', '}': '{', ']': '['}

# Valid parentheses check using a stack
def is_valid_parentheses(s):
    stack = []
    for ch in s:
        if ch in MATCHING:
            if stack and stack[-1] == MATCHING[ch]:
                stack.pop()
            else:
                return 'Not valid'
        else:
            stack.append(ch)
    return stack

print(is_valid_parentheses('(([]))'))

# Min stack: tracks current minimum alongside each push
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        current_min = min(val, self.min_stack[-1] if self.min_stack else float('inf'))
        self.min_stack.append(current_min)
        return self.stack

    def pop(self):
        self.stack.pop()
        self.min_stack.pop()
        return self.stack

    def top(self):
        return self.stack[-1]

    def get_min(self):
        return self.min_stack[-1]

# Evaluate Reverse Polish Notation
def eval_rpn(tokens):
    stack = []
    ops = {'+', '-', '*', '/'}
    for token in tokens:
        if token in ops and len(stack) >= 2:
            a, b = int(stack[-2]), int(stack[-1])
            stack.pop()
            stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(int(a / b))
        else:
            stack.append(token)
    return stack[0]

print(eval_rpn(["2", "1", "-", "3", "*"]))

# Generate all valid parentheses combinations via backtracking
def generate_parentheses(n):
    result = []

    def backtrack(current, open_count, close_count):
        if len(current) == 2 * n:
            result.append(current)
            return
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)

    backtrack("", 0, 0)
    return result

print(generate_parentheses(3))

# Daily temperatures: next warmer day using a monotonic stack
def daily_temperatures(temps):
    wait = [0] * len(temps)
    stack = []
    for i, temp in enumerate(temps):
        while stack and temp > temps[stack[-1]]:
            prev = stack.pop()
            wait[prev] = i - prev
        stack.append(i)
    return wait

print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))

# Car fleet problem: count distinct fleets reaching target
def car_fleet(target, position, speed):
    pairs = sorted(zip(position, speed), reverse=True)
    times = [(target - pos) / spd for pos, spd in pairs]
    stack = []
    for t in times:
        if not stack or stack[-1] < t:
            stack.append(t)
    return len(stack)

target = 12
position = [10, 8, 0, 5, 3]
speed = [2, 4, 1, 1, 3]
print(car_fleet(target, position, speed))

sorted_pos_speed = dict(sorted(zip(position, speed)))
print(sorted_pos_speed)
