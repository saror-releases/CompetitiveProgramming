import sys
def solve(A, B, cA, cB, fA):
    if A >= fA:
        return 0
    nn = ((fA-A+cA-1)//cA)*cB - B
    if nn < 0:
        nn = 0

    while True:
        good = True

        g = fA - A + 1
        if g > cA + 1:
            g = cA + 1
        if g > 5:
            g = 5
        if g > nn + 1:
            g = nn + 1

        for a in range(g):
            totalB = B + (nn - a)
            still = fA - A - a

            if still <= 0:
                continue

            swaps = totalB // cB
            if swaps * cA < still:
                good = False
                break

        if good:
            return nn

        nn += 1
        
inps = sys.stdin.read().strip().split()
it = iter(inps)
t = int(next(it))

for _ in range(t):
    A = int(next(it))
    B = int(next(it))
    cA = int(next(it))
    cB = int(next(it))
    fA = int(next(it))
    print(solve(A, B, cA, cB, fA))
