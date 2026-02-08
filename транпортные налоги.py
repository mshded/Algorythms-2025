def calculate_tax(n, rates_table, queries):
    powers, rates = zip(*rates_table)
    results = []
    for q in queries:
        (l, r) = 0, n - 1
        ans_index = 0
        while l <= r:
            mid = (l + r) // 2
            if powers[mid] < q:
                ans_index = mid
                l = mid + 1
            else:
                r = mid - 1

        if ans_index == n - 1 and q > powers[ans_index]:
            tax = rates[ans_index] * q
        else:
            tax = rates[ans_index] * q

        results.append(tax)

    return results

import sys
input = sys.stdin.read
data = input().split()

idx = 0
n = int(data[idx]); idx += 1
rates_table = []
for _ in range(n):
    b = int(data[idx]); idx += 1
    t = int(data[idx]); idx += 1
    rates_table.append((b, t))

m = int(data[idx]); idx += 1
queries = []
for _ in range(m):
    q = int(data[idx]); idx += 1
    queries.append(q)

results = calculate_tax(n, rates_table, queries)
print("\n".join(map(str, results)))
