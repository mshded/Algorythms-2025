def time_to_minutes(t):
    h, m = map(int, t.split(':'))
    return h * 60 + m

def calculate_min_buses(forward_trips, backward_trips):
    events = []

    for dep, arr in forward_trips:
        events.append((dep, 1, 0))  # отправление из 1 офиса
        events.append((arr, 0, 1))  # прибытие во 2 офис

    for dep, arr in backward_trips:
        events.append((dep, 1, 1))  # отправление из 2 офиса
        events.append((arr, 0, 0))  # прибытие в 1 офис

    events.sort()

    buses = 0
    available_at_first = 0
    available_at_second = 0

    for time, event_type, location in events:
        if event_type == 0:  # прибытие
            if location == 0:  # прибытие в 1 офис
                available_at_first += 1
            else:  # прибытие во 2 офис
                available_at_second += 1
        else:  # отправление
            if location == 0:  # отправление из 1 офиса
                if available_at_first > 0:
                    available_at_first -= 1
                else:
                    buses += 1
            else:  # отправление из 2 офиса
                if available_at_second > 0:
                    available_at_second -= 1
                else:
                    buses += 1

    return buses

N = int(input().strip())
forward_trips = []
for _ in range(N):
    dep_arr = input().strip().split('-')
    dep = time_to_minutes(dep_arr[0])
    arr = time_to_minutes(dep_arr[1])
    forward_trips.append((dep, arr))

M = int(input().strip())
backward_trips = []
for _ in range(M):
    dep_arr = input().strip().split('-')
    dep = time_to_minutes(dep_arr[0])
    arr = time_to_minutes(dep_arr[1])
    backward_trips.append((dep, arr))

result = calculate_min_buses(forward_trips, backward_trips)
print(result)