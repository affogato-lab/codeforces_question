import sys

def string_xor_func(str):
    str_l = len(str)
    if str_l>2: 
        first_half = string_xor_func(str[0: str_l//2])
        second_half = string_xor_func(str[str_l//2+1:str_l])
        if first_half==second_half: return 0
        else: return 1
    elif str_l==2: 
        if str[0]==str[1]: return 0
        else: return 1


lines = sys.stdin.readlines()
n_cases = int(lines[0].strip())

i = 1

while i<(n_cases*3+1):
    n_step = int(lines[i])
    ajisai = lines[i+1].strip().split()
    mai = lines[i+2].strip().split()
    ajisai_score = 0
    mai_score = 0
    print(string_xor_func(ajisai))
    print(string_xor_func(mai))
    '''
    for j in range(n_step):
        if ajisai[j]!=mai[j]:
            if j%2==0: 
                ajisai_score = max(score_xor_func(ajisai_score, ajisai[j]), 
                                   score_xor_func(ajisai_score, mai[j]))
                ajisai[j] = mai[j]
            else: 
                mai_score = max(score_xor_func(mai_score, mai[j]), 
                                score_xor_func(mai_score, ajisai[j]))
                mai[j] = ajisai[j]
        else: 
            ajisai_score = score_xor_func(ajisai_score, ajisai[j])
            mai_score = score_xor_func(mai_score, mai[j])
    if ajisai_score>mai_score: print('Ajisai')
    elif mai_score<ajisai_score: print('Mai')
    else: print('Tie')
    '''
    i+=3
