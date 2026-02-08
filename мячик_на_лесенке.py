def rout(n):
    dp = [0]*(n+1)
    dp[0] = 1
    dp[1] = 1
    if n==1:
        return print(1)
    if n==2:
        return print(2)
    for i in range(2,n+1):
        dp[i]=dp[i-1] + dp[i-2] + dp[i-3]
    return print(dp[i])

n = int(input())
rout(n)