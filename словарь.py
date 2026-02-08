def sentence(s,dict):
    dict.sort(key=len, reverse=True)
    dp = [[] for _ in range(len(s)+1)]
    dp[0] = ['']
    for i in range(len(s)+1):
        if dp[i]:
            for word in dict:
                end = i + len(word)
                if end<=len(s) and s[i:end]==word:
                    dp[end].append(word)
    res = []
    pos = len(s)
    while pos>0:
        if dp[pos]:
            word = dp[pos][0]
            res.append(word)
            pos-=len(word)
    res.reverse()
    return print(' '.join(res))

s = str(input().strip())
n = int(input())
dict = []
for _ in range(n):
    dict.append(input().strip())
sentence(s,dict)