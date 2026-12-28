# Enter your code here. Read input from STDIN. Print output to STDOUT
test_case = int(input())
for i in range(test_case):
    ele_in_A = int(input())
    A = set((map(int,input().split())))
    ele_in_B = int(input())
    B = set((map(int,input().split())))

    print(A <= B)
