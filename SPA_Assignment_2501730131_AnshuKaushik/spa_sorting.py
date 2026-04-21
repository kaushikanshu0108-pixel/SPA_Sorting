import time
import random

# -------------------------------
# Insertion Sort
# -------------------------------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
    return arr


# -------------------------------
# Merge Sort
# -------------------------------
def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


# -------------------------------
# Quick Sort (FIXED VERSION)
# -------------------------------
def partition(arr, low, high):
    # Random pivot selection
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high):
    # Tail recursion optimization
    while low < high:
        pi = partition(arr, low, high)

        # Recur on smaller side first
        if pi - low < high - pi:
            quick_sort(arr, low, pi - 1)
            low = pi + 1
        else:
            quick_sort(arr, pi + 1, high)
            high = pi - 1


# -------------------------------
# Timing Function
# -------------------------------
def measure_time(sort_func, arr, is_quick=False):
    arr_copy = arr.copy()

    start = time.time()

    if is_quick:
        sort_func(arr_copy, 0, len(arr_copy) - 1)
    else:
        sort_func(arr_copy)

    end = time.time()

    return (end - start) * 1000  # milliseconds


# -------------------------------
# Dataset Generator
# -------------------------------
def generate_datasets():
    sizes = [1000, 5000, 10000]
    datasets = {}

    random.seed(42)  # for consistent results

    for size in sizes:
        random_list = [random.randint(1, 100000) for _ in range(size)]
        sorted_list = sorted(random_list)
        reverse_list = sorted_list[::-1]

        datasets[size] = {
            "random": random_list,
            "sorted": sorted_list,
            "reverse": reverse_list
        }

    return datasets


# -------------------------------
# Main Function
# -------------------------------
def main():
    print("Correctness Check:")
    test = [5, 2, 9, 1, 5, 6]

    print("Original:", test)
    print("Insertion:", insertion_sort(test.copy()))
    print("Merge:", merge_sort(test.copy()))

    temp = test.copy()
    quick_sort(temp, 0, len(temp) - 1)
    print("Quick:", temp)

    print("\n--- Performance Analysis ---\n")

    datasets = generate_datasets()

    for size in datasets:
        for dtype in datasets[size]:
            arr = datasets[size][dtype]

            t1 = measure_time(insertion_sort, arr)
            t2 = measure_time(merge_sort, arr)
            t3 = measure_time(quick_sort, arr, True)

            print(f"Size: {size}, Type: {dtype}")
            print(f"Insertion Sort: {t1:.2f} ms")
            print(f"Merge Sort: {t2:.2f} ms")
            print(f"Quick Sort: {t3:.2f} ms")
            print("-" * 40)


if __name__ == "__main__":
    main()