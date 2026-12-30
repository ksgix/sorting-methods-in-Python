import random
import time
from methods.bubble import sort_numbers_bubble
from methods.selection import sort_numbers_selection
from methods.insertion import sort_numbers_insertion
from methods.quick import sort_numbers_quick
from methods.heap import sort_numbers_heap
from methods.lambda_sort import sort_numbers_lambda

def generate_numbers(n, a, b):
    values = []
    for _ in range(n):
        values.append(random.randint(a,b))

    return values

def show_lists(original, ordered):
    print("original: ", original)
    print("ordered: ", ordered)
    

n = int(input("number of values: "))
a = int(input("lower bound: "))
b = int(input("upper bound: "))

# Generate the initial list
values = generate_numbers(n, a, b)

# test bubble sort
print("\n--- bubble sort ---")
start_time = time.perf_counter()
ordered_bubble = sort_numbers_bubble(values.copy())
end_time = time.perf_counter()
bubble_time = end_time - start_time
print(f"time taken: {bubble_time:.6f} seconds ({bubble_time * 1000:.2f} ms)")

# test selection sort 
print("\n--- selection sort ---")
start_time = time.perf_counter()
ordered_selection = sort_numbers_selection(values.copy())
end_time = time.perf_counter()
selection_time = end_time - start_time
print(f"time taken: {selection_time:.6f} seconds ({selection_time * 1000:.2f} ms)")

# test insertion sort
print("\n--- insertion sort ---")
start_time = time.perf_counter()
ordered_insertion = sort_numbers_insertion(values.copy())
end_time = time.perf_counter()
insertion_time = end_time - start_time
print(f"time taken: {insertion_time:.6f} seconds ({insertion_time * 1000:.2f} ms)")

# test merge sort
print("\n--- quick sort ---")
start_time = time.perf_counter()
ordered_merge = sort_numbers_quick(values.copy())
end_time = time.perf_counter()
merge_time = end_time - start_time
print(f"time taken: {merge_time:.6f} seconds ({merge_time * 1000:.2f} ms)")

# test heap sort
print("\n--- heap sort ---")
start_time = time.perf_counter()
ordered_heap = sort_numbers_heap(values.copy())
end_time = time.perf_counter()
heap_time = end_time - start_time
print(f"time taken: {heap_time:.6f} seconds ({heap_time * 1000:.2f} ms)")

# test lambda sort
print("\n--- lambda sort ---")
start_time = time.perf_counter()
ordered_lambda = sort_numbers_lambda(values.copy())
end_time = time.perf_counter()
lambda_time = end_time - start_time
print(f"time taken: {heap_time:.6f} seconds ({lambda_time * 1000:.2f} ms)")