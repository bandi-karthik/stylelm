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

def gen_valid_par(cur_string,open_cnt, close_cnt,n,result):

    if len(cur_string) ==2*n:
        result.append(cur_string)
        return

    if open_cnt < n:

        gen_valid_par(cur_string + '(', open_cnt+1,close_cnt,n,result)

    if close_cnt<open_cnt:

        gen_valid_par(cur_string + ')',open_cnt,close_cnt+1,n,result)



result = []
gen_valid_par("",0,0,3,result)
print(result)

temp = [73, 74, 75, 71, 69, 72, 76, 73]
wait = [0]*len(temp)
stack = []


for i in range(len(temp)):
    while stack and temp[i] > temp[stack[-1]]:
        prev_index = stack.pop()
        wait[prev_index] = i - prev_index 


    stack.append(i)


print(wait)

target = 12
position = [10, 8, 0, 5, 3]
speed = [2, 4, 1, 1, 3]

d = {}
time = []
for i in range(len(position)):
    d[position[i]] = speed[i]

d = dict(sorted(d.items(),key=lambda x: x[0],reverse=True))

stack = []

for i,j in d.items(): 
    time.append((target-i)//j)


for i in time:
    if not stack or stack[-1] < i:
        stack.append(i)

print(len(stack))

a = dict(sorted(zip(position,speed)))

a
