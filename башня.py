def castle(n,k,a):
    z = [0]*(n-k+1)
    for start in range(n-k+1):
        minA = 10 ** 6
        sumAi = 0
        for i in range(start, start+k):
            if a[i]<minA:
                minA = a[i]
            sumAi+=a[i]
        z[start] = sumAi*minA
    dp = [0]*(n+1) #неприступность
    prev = [-1]*(n+1) #путь
    for i in range(1,n+1):
        dp[i] = dp[i-1]
        prev[i] = prev[i-1]

        if i>=k:
            start_pos = i-k
            new = dp[start_pos]+z[start_pos]
            if new>dp[i]:
                dp[i] = new
                prev[i] = start_pos

    towers = []
    pos = n
    while pos>0:
        if prev[pos]!=-1:
            towers.append(prev[pos]+1)
            pos = prev[pos]
        else:
            pos -= 1
    towers.reverse()
    print(len(towers))
    print(' '.join(map(str,towers)))
    return

nk = list(map(int,(input().split())))
n = nk[0]
k = nk[1]
a = list(map(int,input().split()))
castle(n,k,a)
