# Enter your code here. Read input from STDIN. Print output to STDOUT
from itertools import combinations

n = int(input())
string = input().split()
k = int(input())

print(
    len(tuple(i for i in combinations(string, k) if 'a' in i))
    /len(tuple(j for j in combinations(string, k)))
    )
