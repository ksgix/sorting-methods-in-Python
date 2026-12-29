def sort_numbers_quick(values):
    ordered = []
    for item in values:
        ordered.append(item)

        pivot = values[-1]
        smaller = []
        larger = []

        for i in values[:-1]:
            if i <= pivot:
                smaller.append(i)
            else:
                larger.append(i)
