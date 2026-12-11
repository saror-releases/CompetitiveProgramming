import sys
def highbit(val):
    posi = -1
    while val > 0:
        posi += 1
        val //= 2
    return posi

inps = sys.stdin.read().strip().split()
aaaaa = iter(inps)
t = int(next(aaaaa))
out = []
for i in range(t):
    a =int(next(aaaaa))
    b =int(next(aaaaa))
    if ((a == b)):
        out.append("0")
        continue
    if (highbit(b) > highbit(a)):
        out.append("-1")
        continue
    if (a >> highbit(b)) & 1:
        x = a ^ b
        out.append("1")
        out.append(str(x))
        continue
    x1 = 1 << highbit(b)
    after = a ^ x1
    out.append("2")
    out.append(f"{1 << highbit(b)} {after^b}")

sys.stdout.write("\n".join(out))


