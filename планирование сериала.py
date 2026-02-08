def optimal_episodes(n, s, a):
    episodes = sorted(set(s))

    l, r = 0, len(episodes) - 1

    while l < r:
        mid = (l + r) // 2
        cost_mid = sum(abs(episodes[mid] - s[i]) * a[i] for i in range(n))
        cost_mid_plus = sum(abs(episodes[mid + 1] - s[i]) * a[i] for i in range(n))

        if cost_mid_plus < cost_mid:
            l = mid + 1
        else:
            r = mid

    best_e = episodes[l]
    total_cost = sum(abs(best_e - s[i]) * a[i] for i in range(n))

    return best_e, total_cost

n = int(input())
s = list(map(int, input().split()))
a = list(map(int, input().split()))

result = optimal_episodes(n, s, a)
print(result[0], result[1])