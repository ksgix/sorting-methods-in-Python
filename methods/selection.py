def sort_numbers_selection(values):
    ordered = []
    n = len(values)
    for item in values:
        ordered.append(item)

    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if ordered[j] < ordered[min_idx]:
                min_idx = j

        temp = ordered[i]
        ordered[i] = ordered[min_idx]
        ordered[min_idx] = temp
    return ordered
