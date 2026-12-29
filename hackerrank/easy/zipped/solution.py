# Enter your code here. Read input from STDIN. Print output to STDOUT
n = list(map(int, input().split()))
n0, n1 = n[0], n[1]
l1 = []
for i in range(n[1]):
    l1.append(list(map(float, input().split())))
l2 = list(zip(*l1))
for i in range(len(l2)):
    print(sum(l2[i])/len(l2[i]))
