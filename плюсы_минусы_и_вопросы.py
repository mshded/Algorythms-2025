def maxdis(n, m, a):
    row_max = []
    row_min = []

    for i in range(n):
        plus, minus, quest = 0, 0, 0
        for j in range(m):
            if a[i][j] == '+':
                plus += 1
            elif a[i][j] == '-':
                minus += 1
            elif a[i][j] == '?':
                quest += 1
        row_max.append(plus + quest - minus)
        row_min.append(plus - minus - quest)

    col_max = []
    col_min = []

    for j in range(m):
        plus, minus, quest = 0, 0, 0
        for i in range(n):
            if a[i][j] == '+':
                plus += 1
            elif a[i][j] == '-':
                minus += 1
            elif a[i][j] == '?':
                quest += 1
        col_max.append(plus + quest - minus)
        col_min.append(plus - minus - quest)

    result = -float('inf')

    for i in range(n):
        for j in range(m):
            max_row_sum = row_max[i]
            min_col_sum = col_min[j]

            if a[i][j] == '?':
                current_diff = (row_max[i]) - (col_min[j] + 2)
                current_diff2 = (row_max[i] - 2) - (col_min[j])
                current_diff = max(current_diff, current_diff2)
            else:
                current_diff = max_row_sum - min_col_sum

            result = max(result, current_diff)

    return result

nm = list(map(int, input().split()))
n = nm[0]
m = nm[1]
a = []
for _ in range(n):
    line = input().strip()
    a.append(line)
print(maxdis(n, m, a))