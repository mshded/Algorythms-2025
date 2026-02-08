def count(s):
    n = len(s)
    freq = {}
    for i in s:
        freq[i] = freq.get(i, 0) + 1
    sum = 0
    for i in freq:
        sum += freq.get(i)*(freq.get(i)-1)/2
    return print(round(1+(n*(n-1)/2)-sum))

s = str(input())
count(s)