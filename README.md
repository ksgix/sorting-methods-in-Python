# Sorting Algorithms in Python

A collection of sorting algorithm implementations written in Python for educational and practical learning purposes.

The project explores how different sorting algorithms work, how they organize data, and how their performance differs.

## Implemented Algorithms

- **Bubble Sort** – Repeatedly compares adjacent elements and swaps them when necessary.
- **Selection Sort** – Finds the smallest element and places it in its correct position.
- **Insertion Sort** – Builds a sorted list by inserting elements into their appropriate positions.
- **Quick Sort** – Uses a pivot to partition elements into smaller and larger groups recursively.
- **Heap Sort** – Uses a binary heap to sort elements.
- **Lambda Sort** – Sorting implementation using Python's lambda expressions.

## Project Structure

```text
sorting-methods-in-python/
│
├── methods/
│   ├── bubble.py
│   ├── selection.py
│   ├── insertion.py
│   ├── quick.py
│   ├── heap.py
│   └── lambda_sort.py
│
├── correctness-test.py
└── README.md
```

## Requirements

- Python 3.10+
- pytest

## Running Tests

Run the correctness test suite:

```bash
python -m pytest correctness-test.py -v
```

The tests compare the output of each sorting implementation against Python's built-in `sorted()` function.

The test suite includes:
- Empty and single-element lists.
- Positive and negative numbers.
- Duplicate elements.
- Already sorted and reverse-sorted lists.
- Randomly generated input lists.

## Purpose

The main goal of this project is to practise implementing fundamental sorting algorithms, understand recursion and iteration, and explore software testing with pytest.