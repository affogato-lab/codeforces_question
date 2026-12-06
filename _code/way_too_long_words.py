import sys 

input_case = sys.stdin.readlines()
N = int(input_case[0])+1
for i in range(1, N):
    word = input_case[i].strip()
    if len(word)<=10: print(word)
    else: 
        shorted = word[0]+str(len(word)-2)+word[-1]
        print(shorted)