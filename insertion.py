def sort_numbers_insertion(values):
    ordered = []

    for item in values:
        ordered.append(item)

        # -1 accesses the last element (the current item we want to insert).
        # len(ordered) - 2 gives the index of the element immediately before it.
        key = ordered[-1]
        j = len(ordered) - 2

        while j >= 0 and ordered[j] > key:
            ordered[j + 1] = ordered[j]
            j -= 1

        ordered[j + 1] = key

    return ordered