import sys
inps = sys.stdin.read().strip().split()
aaaaa = iter(inps)
t = int(next(aaaaa))
def solve(a):
    returnable = []
    for i, value in enumerate(a[::-1]):
        i = -i+len(a)
        ahead = a[i: len(a)]
        behind = a[0: i-1]
        count = 0
        maxcount = 0
        if (len(behind) > 0):
            for x,val in enumerate(behind[::-1]):
                x = -x+len(behind)
                if (val <= value):
                    if (len(ahead) > 0):
                        for z,valll in enumerate(ahead):
                            if (valll >= value):
                                maxcount = 100
                                count = 100
                    for j in a[0:(x-1)]:
                        if (j <= val):
                            maxcount = 100
                            break
                if (maxcount > count):
                    count = maxcount
        maxcount = count
        if (len(ahead) > 0):
            for x,val in enumerate(ahead):
                if (val >= value):
                    if count == 1:
                        maxcount = 10
                        count = 10
                        break
                        
                    for j in a[i+x+1:len(a)]:
                        if (j >= val):
                            maxcount = 100
                            break
                if (maxcount > count):
                    count = maxcount
    
        if (maxcount >= 2):
            returnable.append(1)
        else:
            returnable.append(0)
    aaa= returnable[::-1]
    for i in aaa:
        print(i, end=" ")
                            
        






for i in range(t):
    a =int(next(aaaaa))
    x = []
    for j in range(a):
        x.append(int(next(aaaaa)))
    solve(x)
    print()
