def game(n, m, a):
    for i in range(n):
        for j in range(m - 4):
            if a[i][j] == a[i][j + 1] == a[i][j + 2] == a[i][j + 3] == a[i][j + 4] and a[i][j] != '.':
                return print('Yes')

    for j in range(m):
        for i in range(n - 4):
            if a[i][j] == a[i + 1][j] == a[i + 2][j] == a[i + 3][j] == a[i + 4][j] and a[i][j] != '.':
                return print('Yes')

    for i in range(n - 4):
        for j in range(m - 4):
            if a[i][j] == a[i + 1][j + 1] == a[i + 2][j + 2] == a[i + 3][j + 3] == a[i + 4][j + 4] and a[i][j] != '.':
                return print('Yes')

    for i in range(4, n):
        for j in range(m - 4):
            if a[i][j] == a[i - 1][j + 1] == a[i - 2][j + 2] == a[i - 3][j + 3] == a[i - 4][j + 4] and a[i][j] != '.':
                return print('Yes')

    return print('No')

nm = list(map(int, input().split()))
n = nm[0]
m = nm[1]
a = []
for _ in range(n):
    line = input().strip()
    a.append(line)

game(n, m, a)