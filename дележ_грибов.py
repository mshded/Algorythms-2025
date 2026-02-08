def happy(n,a):
    sumV = int()
    sumM = int()
    maxA = 0
    minA = max(a)
    for i in range(n):
        if a[i]>=maxA:
            if i%2!=0:
                maxA = a[i]
                indexM = i
        if a[i]<=minA:
            if i%2==0:
                minA = a[i]
                indexm = i
    if maxA>minA:
        a[indexM],a[indexm] = a[indexm],a[indexM]
    for i in range(n):
        if i%2==0:
            sumV += a[i]
        else:
            sumM += a[i]
    h = sumV - sumM

    return print(h)

n1 = int(input())
a1 = list(map(int,input().split()))
happy(n1,a1)
