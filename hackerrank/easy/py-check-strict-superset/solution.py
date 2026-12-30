# Enter your code here. Read input from STDIN. Print output to STDOUT
A = set(map(int, input().split()))
is_all_superset = True
for i in range(int(input())):
    other = set(map(int, input().split()))
    
    # if not A > other:
    if not A.intersection(other) == other and A != other:
        is_all_superset = False
        break

print(is_all_superset)
