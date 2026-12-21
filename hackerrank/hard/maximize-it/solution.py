# Enter your code here. Read input from STDIN. Print output to STDOUT
from itertools import product
K, M = map(int, input().split())
result = []
for i in range(K):
    N, *NList = map(int, input().split())
    result.append(NList)
result = list(product(*result))
current_max = 0
for i in result:
    sq_list = [pow(j, 2) for j in i]
    if sum(sq_list) % M > current_max:
        current_max = sum(sq_list) % M
print(current_max)
