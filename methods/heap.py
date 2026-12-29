def heap(values, n, i):
    largest = i    
    l = 2 * i + 1    
    r = 2 * i + 2  

    if l < n and values[l] > values[largest]:
        largest = l

    if r < n and values[r] > values[largest]:
        largest = r

    if largest != i:
        values[i], values[largest] = values[largest], values[i]
        heap(values, n, largest)

def sort_numbers_heap(values):
    ordered = []
    for item in values:
            ordered.append(item)

    n = len(values)

    for i in range(n // 2 - 1, -1, -1):
        heap(values, n, i)

    for i in range(n - 1, 0, -1):
        values[i], values[0] = values[0], values[i]  
        heap(values, i, 0)