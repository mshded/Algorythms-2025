def friendship_competition(n, a):
    prefix = [0] * (n + 1)
    suffix = [0] * (n + 2)

    for i in range(1, n + 1):
        prefix[i] = prefix[i - 1] + a[i - 1]

    for i in range(n, 0, -1):
        suffix[i] = suffix[i + 1] + a[i - 1]

    min_diff = float('inf')
    best_l = 1
    best_r = n

    for l in range(1, n):
        left_r = l + 1
        right_r = n

        while left_r <= right_r:
            mid = (left_r + right_r) // 2
            diff = prefix[l] - suffix[mid]

            if abs(diff) < min_diff:
                min_diff = abs(diff)
                best_l = l
                best_r = mid

            if diff == 0:
                break
            elif diff > 0:
                right_r = mid - 1
            else:
                left_r = mid + 1

    return min_diff, best_l, best_r

n = int(input())
a = list(map(int, input().split()))

result = friendship_competition(n, a)
print(result[0], result[1], result[2])