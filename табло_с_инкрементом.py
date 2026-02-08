def last(n,k):
    for _ in range(min(k,12)):
        last = n%10
        if last==0:
            break
        n+=last
    if k<=12:
        return print(n)
    if n%10!=0:
        cycles = (k-12)//4
        newk = (k-12)%4
        n+=cycles*20
        for _ in range(newk):
            n+=n%10
    return print(n)

nk = list(map(int, input().split()))
n = nk[0]
k = nk[1]
last(n,k)
