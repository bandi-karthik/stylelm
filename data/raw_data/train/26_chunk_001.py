d = {'}':'{', ')':'(',']':'['}

a= '(([]))'

stack = []

for i in a:
    if i in d:
        if stack and stack[-1] == d[i]:
            stack.pop()
        else:
            print('Not valid')

    else:
        stack.append(i)
        print(stack)

print(stack)

class minstack:
    def __init__(self):
        self.stack = []
        self.min_stack = []
    def push(self,a):
        self.stack.append(a)
        self.min_stack.append(min(a, self.min_stack[-1] if self.min_stack else float('inf')))

        return self.stack
    def top(self,a):
        return self.stack[-1]
    def pop(self):
        self.stack.pop()
        self.min_stack.pop()
        return self.stack

    def getmin(self):
        return self.min_stack[-1]

stack = []

first=second=1
d = ['*','-','/','+']

tokens = ["2", "1", "-", "3", "*"]

for i in tokens:

    if i in d and stack:
        first = int(stack[-2])
        second = int(stack[-1])
        if i =='*':
            cur = first*second 
        elif i =='-':
            cur = first-second
        elif i=='/':
            cur = first//second 
        elif i =='+':
            cur = first + second


        stack.pop()
        stack.pop()

        stack.append(cur)


    else:
        stack.append(i)


print(stack[0])
