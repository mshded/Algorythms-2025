def count_winners(N, L, W, cars):
    finish_times = []

    for i in range(N):
        x, y, vx, vy = cars[i]

        if vx <= 0:
            continue

        t_finish = (L - x) / vx

        y_at_finish = y + vy * t_finish

        if y_at_finish <= 0 or y_at_finish >= W:
            continue

        valid = True

        for j in range(N):
            if i == j:
                continue

            xj, yj, vxj, vyj = cars[j]

            A = vx - vxj
            B = xj - x
            C = vy - vyj
            D = yj - y

            if abs(A) < 1e-12 and abs(C) < 1e-12:
                if abs(B) < 1e-12 and abs(D) < 1e-12:
                    valid = False
                    break
                continue

            if abs(A) < 1e-12:
                if abs(B) > 1e-12:
                    continue
                t = -D / C
                if 0 <= t <= t_finish:
                    valid = False
                    break
                continue

            if abs(C) < 1e-12:
                if abs(D) > 1e-12:
                    continue
                t = -B / A
                if 0 <= t <= t_finish:
                    valid = False
                    break
                continue

            t1 = -B / A
            t2 = -D / C

            if abs(t1 - t2) < 1e-12 and 0 <= t1 <= t_finish:
                valid = False
                break

        if valid:
            finish_times.append((t_finish, i + 1))

    if not finish_times:
        return []

    min_time = min(t for t, _ in finish_times)
    winners = [idx for t, idx in finish_times if abs(t - min_time) < 1e-12]

    return sorted(winners)


N, L, W = map(int, input().split())
cars = []
for _ in range(N):
    cars.append(list(map(int, input().split())))

winners = count_winners(N, L, W, cars)
print(len(winners))
if winners:
    print(' '.join(map(str, winners)))