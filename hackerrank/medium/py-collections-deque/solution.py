# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import deque
n = int(input())
d = deque()
for _ in range(n):
    cmd, *args = input().split()
    getattr(d, cmd)(*map(int, args))
print(' '.join(map(str,d)))
