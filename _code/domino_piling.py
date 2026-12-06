import sys 

dim = sys.stdin.read().split()
M = int(dim[0])
N = int(dim[1])
area = M*N 
print(area//2)