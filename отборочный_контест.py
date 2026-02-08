def tema(n, k, a):
    freq = {}
    for i in a:
        freq[i] = freq.get(i, 0) + 1

    ans = list(freq.keys())

    if len(ans) >= k:
        return print(' '.join(map(str, ans[:k])))

    topics_list = list(freq.items())
    for i in range(len(topics_list)):
        for j in range(i + 1, len(topics_list)):
            if topics_list[j][1] > topics_list[i][1]:
                topics_list[i], topics_list[j] = topics_list[j], topics_list[i]

    sorted_topics = [item[0] for item in topics_list]

    for i in range(k - len(ans)):
        topic_index = i % len(sorted_topics)
        ans.append(sorted_topics[topic_index])

    return print(' '.join(map(str, ans)))

nk = list(map(int, input().split()))
n = nk[0]
k = nk[1]
a = list(map(int, input().split()))
tema(n, k, a)