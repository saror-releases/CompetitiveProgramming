import sys

inps = sys.stdin.read().strip().split()
aaaaa = iter(inps)

t = int(next(aaaaa))
k = int(next(aaaaa))

def solve(n, s):


    if n % 2 == 1:
        print(-1)
        return 0

    arr = []
    for i in range(n):
        arr.append(s[i*3:i*3+3])

    # print(arr)
    if arr[:n//2] == arr[n//2:]:
        print(1)
        x = []
        for i in range(n*3):
            x.append("1")
        print(" ".join(x))
        return 0

    if k == 1:
        m = 3
    else:
        m = 2
    ans = []
    for i in range(3 * n):
        ans.append(0)

    for i in range(n):
        if (i%2)==0:
            val= 1
        else:
            val= 2
        for j in range(3):
            ans[i*3 +j] = val
        # print("after block", i, ans)

    if m == 3:
        for j in range(3):
            ans[j] = 3
    print(m)
    out = []
    for x in ans:
        print(x, end=" ")
    


for i in range(t):
    a = int(next(aaaaa))
    b = next(aaaaa)
    solve(a, b)
