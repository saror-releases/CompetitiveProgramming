import sys
inps = sys.stdin.read().strip().split()
aaaaa = iter(inps)
N = int(next(aaaaa))
H = int(next(aaaaa))
a = {}
for i in range(1,N+1):
    a[i] = int(next(aaaaa))
k = int(next(aaaaa))
wins = []
for i in range(k):
    wins.append(int(next(aaaaa)))
q = int(next(aaaaa))
times = []
hand = {}
queue = {}
def solve(q):
    out = 0
    hand = dict(list(a.items())[:H])
    queue = dict(list(a.items())[H:])
    while q > 0:
        small = None
        ind = None

        for i in wins:
            if i in hand:
                if small is None or hand[i] < small:
                    small = hand[i]
                    ind = i

        if ind is None:
            ind = min(hand, key=lambda x: hand[x])
            cost = hand[ind]
        else:
            cost = hand[ind]
            out += 1

        if q < cost:
            break
        q-=cost

        v = hand.pop(ind)
        if queue:
            aaa = next(iter(queue))
            v1 = queue.pop(aaa)
            queue[ind] = v
            hand[aaa] = v1
        else:
            hand[ind] = v
    print(out)
       
        
for i in range(q):
    solve(int(next(aaaaa)))
