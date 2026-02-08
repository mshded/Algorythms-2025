def rbinsearch(a,b,s,l,r):
    ans = -1
    while l<r:
        mid = (l+r+1)//2
        area = (mid - a)*(mid - b)
        if area == s:
            ans = mid
            break
        elif area<s:
            l = mid+1
        else:
            r = mid-1
    return (print(ans))

abs = list(map(int, input().split()))
a = abs[0]
b = abs[1]
s = abs[2]
l = max(a,b)+1
r = 10**9

rbinsearch(a,b,s,l,r)