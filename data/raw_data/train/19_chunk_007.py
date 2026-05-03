# Longest substring with k disticnt elements

mystr = "araaci"
k = 2 

cur = {}

max_lenght = 0

start = 0
for end in range(len(mystr)):
    cur[mystr[end]] = cur.get(mystr[end],0)+1

    while len(cur) > k:
        cur[mystr[start]] = cur[mystr[start]] -1 
        if cur[mystr[start]] == 0:
            del cur[mystr[start]]
        start = start+1 

    current_lenght = end-start +1 

    max_lenght = max(current_lenght, max_lenght)

print(max_lenght)

# Longest substring without repeating characters 

str = "abcabcbb"

start = 0
cur = {}
max_lenght = 0

str_start = str_end = 0

for end in range(len(str)):
    
    while str[end] in cur:

        del cur[str[start]]
        start = start +1
    
    cur[str[end]] = 1
    current_lenght = end-start +1 

    if current_lenght>max_lenght:
        max_lenght = current_lenght
        str_start=start
        str_end = end 
print(max_lenght)
print(str_start, str_end)

# Longest substring WITH REPEATING elemnts

a= 'aabbbcccc'

prev_char = ''
cnt = 0
max_cnt = 0
for i in a:
    if i == prev_char:
        cnt = cnt+1
    else:
        cnt = 1
        prev_char = i 

    if cnt > max_cnt :
        max_cnt = cnt 

print(cnt, prev_char)
