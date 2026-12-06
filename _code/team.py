import sys 

input_case = sys.stdin.readlines()
N = int(input_case[0])+1

total = 0
for i in range(1, N):
    n = 0
    w = input_case[i].split()
    for i in w:
        if i=='1': 
            n+=1
            if n>1: break
    if n>1: total+=1
print(total)