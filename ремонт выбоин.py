import heapq

def solve_road_repair(n, m, k, a, routes):
    coverage = [0] * (n + 2)
    for l, r in routes:
        coverage[l] += 1
        coverage[r + 1] -= 1

    for i in range(1, n + 1):
        coverage[i] += coverage[i - 1]

    heap = []
    for i in range(1, n + 1):
        if a[i - 1] > 0 and coverage[i] > 0:
            heapq.heappush(heap, (-coverage[i], a[i - 1], i))

    remaining_k = k
    total_discomfort = 0
    for i in range(1, n + 1):
        total_discomfort += a[i - 1] * coverage[i]

    while remaining_k > 0 and heap:
        cov, bumps, idx = heapq.heappop(heap)
        cov = -cov

        repair = min(bumps, remaining_k)
        total_discomfort -= cov * repair
        remaining_k -= repair

        new_bumps = bumps - repair
        if new_bumps > 0:
            heapq.heappush(heap, (-cov, new_bumps, idx))

    return total_discomfort

n, m, k = map(int, input().split())
a = list(map(int, input().split()))
routes = []
for _ in range(m):
    l, r = map(int, input().split())
    routes.append((l, r))

result = solve_road_repair(n, m, k, a, routes)
print(result)