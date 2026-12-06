import sys 

input_case = sys.stdin.readlines()

N = int(input_case[0])+1
r = 0
for i in range(1, N):
    command = input_case[i]
    if '++' in command:
        r+=1
    else: r-=1
print(r)