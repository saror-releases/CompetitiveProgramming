import sys
inps = sys.stdin.read().strip().split()
aaaaa = iter(inps)
T = int(next(aaaaa))
def remove(x):
    pass
def solve(points, N):
    parities = []
    for  x, y in points:
        parities.append((x+y)%2)
    zz = sum(parities)
    if (zz == 0) or (zz == N):
        print("NO")
    else:
        print("YES")



for i in range(T):
    N =int(next(aaaaa))
    x = []
    for i in range(N):
        x.append((int(next(aaaaa)), int(next(aaaaa))))
    solve(x, N)
