def selection_sort(hooks):
    n = len(hooks)
    for i in range(n):
        m = i
        for j in range(i + 1, n):
            if hooks[j][1] < hooks[m][1]:
                m = j
        hooks[i], hooks[m] = hooks[m], hooks[i]
    return hooks
def fits(coords, d, k):
    count, prev = 1, coords[0]
    for c in coords[1:]:
        if c - prev >= d:
            count += 1
            prev = c
            if count == k:
                return True
    return count >= k
def main():
    n, k = map(int, input().split())
    hooks = []
    for _ in range(n):
        parts = input().split()
        hooks.append([parts[0], int(parts[1])])
    hooks = selection_sort(hooks)
    coords = [x for _, x in hooks]
    # Бинарный поиск по ответу: low проходит проверку, high — нет
    low, high = 0, coords[-1] - coords[0] + 1
    while high - low > 1:
        middle = (low + high) // 2
        if fits(coords, middle, k):
            low = middle
        else:
            high = middle
    # Восстанавливаем самый левый план: каждый раз берём ближайший подходящий крючок
    picked = [0]
    for i in range(1, n):
        if coords[i] - coords[picked[-1]] >= low:
            picked.append(i)
    print(f"Расстояние: {low} см")
    for i in picked:
        print(hooks[i][0], hooks[i][1])
main()