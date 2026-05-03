def is_valid_parentheses(text):
    matching_open = {'}': '{', ')': '(', ']': '['}
    stack = []
    for character in text:
        if character in matching_open:
            if not stack or stack[-1] != matching_open[character]:
                print('Not valid')
                return False
            stack.pop()
        else:
            stack.append(character)
            print(stack)
    print(stack)
    return not stack


class MinStack:
    def __init__(self):
        self.stack = []
        self.minimum_stack = []

    def push(self, value):
        self.stack.append(value)
        current_minimum = min(value, self.minimum_stack[-1] if self.minimum_stack else float('inf'))
        self.minimum_stack.append(current_minimum)
        return self.stack

    def top(self):
        return self.stack[-1]

    def pop(self):
        self.stack.pop()
        self.minimum_stack.pop()
        return self.stack

    def get_min(self):
        return self.minimum_stack[-1]


def evaluate_reverse_polish_notation(tokens):
    operators = {'*', '-', '/', '+'}
    stack = []
    for token in tokens:
        if token in operators:
            left_value = int(stack[-2])
            right_value = int(stack[-1])
            if token == '*':
                result = left_value * right_value
            elif token == '-':
                result = left_value - right_value
            elif token == '/':
                result = left_value // right_value
            else:
                result = left_value + right_value
            stack.pop()
            stack.pop()
            stack.append(result)
        else:
            stack.append(token)
    return stack[0]


is_valid_parentheses('(([]))')
print(evaluate_reverse_polish_notation(["2", "1", "-", "3", "*"]))
