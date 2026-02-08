def order(n, m, w, a):
    k = n // m
    freq = {}
    for i in range(m):
        piece = a[i]
        if piece not in freq:
            freq[piece] = []
        freq[piece].append(i + 1)

    result = []
    for i in range(0, n, k):
        current_piece = w[i:i + k]
        idx = freq[current_piece].pop()
        result.append(idx)

    return print(' '.join(map(str, result)))

nm = list(map(int, input().split()))
n = nm[0]
m = nm[1]
w = input().strip()
a = []
for _ in range(m):
    a.append(input().strip())
order(n, m, w, a)