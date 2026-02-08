def f(n, graph, degree, a, b):
    # Читаем ВСЕ рёбра
    for _ in range(n - 1):
        graph[a].append(b)
        graph[b].append(a)

    leaves = []
    for i in range(1, n + 1):
        if len(graph[i]) == 1:
            leaves.append(i)

    min_dist = n + 1

    for start in leaves:
        dist = [-1] * (n + 1)
        dist[start] = 0
        q = [start]
        head = 0

        while head < len(q):
            u = q[head]
            head += 1
            for v in graph[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    if len(graph[v]) == 1 and v != start:
                        if dist[v] < min_dist:
                            min_dist = dist[v]
                    else:
                        q.append(v)

    print(min_dist)

n = int(input().strip())
graph = [[] for _ in range(n + 1)]
degree = [0] * (n + 1)
a, b = map(int, input().split())
f(n, graph, degree, a, b)