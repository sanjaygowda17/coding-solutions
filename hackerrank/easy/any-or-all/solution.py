# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
arr = list(map(str, input().split()))
print(all(int(x) > 0 for x in arr) and any(x == x[::-1] for x in arr))
