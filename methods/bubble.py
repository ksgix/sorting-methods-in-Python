def sort_numbers_bubble(values):
    ordered = []
    for item in values:
        ordered.append(item)
    
        # bubble sort
    for i in range(len(ordered) - 1):
        swapped = False
        for j in range(len(ordered) - 1 - i):
            if ordered[j] > ordered[j + 1]:
                ordered[j], ordered[j + 1] = ordered[j + 1], ordered[j]
                swapped = True
        if not swapped:
            break
    return ordered  