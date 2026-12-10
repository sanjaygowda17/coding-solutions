# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import deque

for _ in range (int(input())):
    result = True
    last = float('inf')
    int(input())
    blocks = deque(map(int, input().split()))
    
    while blocks:
        pick = blocks.popleft() if blocks[0] >= blocks[-1] else blocks.pop()
        if pick <= last:
            last = pick
        else:
            result = False
            break
            
    print('Yes' if result else 'No')
