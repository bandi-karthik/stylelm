a = []
if not a:
    print('yes')

a =["eat","tea","tan","ate","nat","bat"]

b='abt'
for i in a:
    print(tuple(sorted(i)))
    if sorted(i) == b:
        print('yes')

d= {}
strs = ["eat","tea","tan","ate","nat","bat"]

for i in strs:
    a= tuple(sorted(i))
    d.setdefault(a,[]).append(i)
print(list(d.values()))

nums = ['1']

print(''.join(nums))

s = '4#neet4#code4#love3#you'
b = []

for i in range(len(s)):
    if s[i] == '#':
        b.append(s[i+1:i+int(s[i-1])+1])
print(b)
