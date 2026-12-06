import sys 

input_case = sys.stdin.readlines()
m = 0
n = 0
for l in input_case:
    row = l.split()
    for i in range(5):
        if row[i]=='1':
            n = i
            break 
    if n>0: break 
    else: m+=1
h = abs(m-2)
v = abs(n-2)
print(h+v)