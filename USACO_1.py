import sys

inps = sys.stdin.read().strip().split()
aaaaa = iter(inps)

t = int(next(aaaaa))
k = int(next(aaaaa))
def solve(n, s):
    if n % 2 == 1:
        print(-1)
        return
    arr = []
    for i in range(n):
        arr.append(s[i*3:i*3+3])
    if arr[:n//2] == arr[n//2:]:
        print(1)
        print(" ".join(["1"] * (3 * n)))
        return

    ans = []
    for i in range(3 * n):
        ans.append(1)
    f = 2
    # print(ans)
    up = []
    down = []
    operation = []
    #for i in range(n//2+1):
    #    if arr[i] != arr[i + n//2]:
    #        ff = True
    #        for j in range(3):
    #            ans[i*3 + j] = 2
    for i in range(n//2):
        if arr[i] != arr[i+n//2]:
            found = -1
            for j in range(len(up)):
                if ((up[j]== arr[i]) and ((down[j] == arr[i+n//2]))):
                    found=operation[j]
                    break
            if found==-1:
                up.append(arr[i])
                down.append(arr[i+n//2])
                operation.append(f)
                found =f
                f+= 1


            for j in range(3):
                ans[i*3 + j] = found
    print(f-1)
    print(" ".join(map(str, ans)))


for i in range(t):
    a = int(next(aaaaa))
    b = next(aaaaa)
    solve(a, b)
