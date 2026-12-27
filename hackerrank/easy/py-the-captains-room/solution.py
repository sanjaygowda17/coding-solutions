# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter
n = int(input())
A = list(map(int, input().split()))
B = dict(Counter(A))
for key in B:
        if(B[key] == 1):
            print(key)
