def process_queue(n, x, a, m, queries):
    queue = a[:]
    count = [0] * (n + m + 5)

    for i in range(n):
        count[i + 1] = count[i] + (1 if a[i] >= x else 0)

    start = 0
    end = n
    output = []

    for query in queries:
        parts = query.split()
        t = int(parts[0])

        if t == 1:
            a_val = int(parts[1])
            queue.append(a_val)
            count[end + 1] = count[end] + (1 if a_val >= x else 0)
            end += 1

        elif t == 2:
            start += 1

        else:
            k = int(parts[1])
            result = count[start + k] - count[start]
            output.append(str(result))

    return output

n, x = map(int, input().split())
a = list(map(int, input().split()))
m = int(input())
queries = [input().strip() for _ in range(m)]

results = process_queue(n, x, a, m, queries)
print("\n".join(results))