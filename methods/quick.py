def sort_numbers_quick(values):
    if len(values) <= 1:
        return values
    
    pivot = values[-1]
    smaller = []
    equal = []
    larger = []

    for i in values:
        if i < pivot:
            smaller.append(i)
        elif i > pivot:
            larger.append(i)
        else:
            equal.append(i)

    return (
        sort_numbers_quick(smaller)
        + equal
        + sort_numbers_quick(larger)
    )